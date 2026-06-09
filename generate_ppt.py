#!/usr/bin/env python3
"""Generate PowerPoint from ppt-workshop.md"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import re

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Colors
PRIMARY = RGBColor(0xBE, 0x18, 0x5D)  # Pink
SECONDARY = RGBColor(0x1A, 0x1A, 0x1A)  # Black
DARK_BG = RGBColor(0x1A, 0x1A, 0x2E)  # Dark navy
LIGHT_BG = RGBColor(0xF8, 0xF9, 0xFA)  # Light gray
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0x66, 0x66, 0x66)
LIGHT_GRAY = RGBColor(0xF3, 0xF4, 0xF6)
ACCENT_BLUE = RGBColor(0x3B, 0x82, 0xF6)
CODE_BG = RGBColor(0x1E, 0x1E, 0x2E)

def add_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_textbox(slide, left, top, width, height, text, font_size=18,
                bold=False, color=SECONDARY, alignment=PP_ALIGN.LEFT,
                font_name='Segoe UI'):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top),
                                     Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_shape(slide, left, top, width, height, fill_color, border=False):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top),
        Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if not border:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape

def make_title_slide(title, subtitle, dark=False):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    add_bg(slide, DARK_BG if dark else WHITE)

    # Accent bar at top
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0,
                                  prs.slide_width, Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = PRIMARY
    bar.line.fill.background()

    add_textbox(slide, 1.5, 2.0, 10, 1.5, title, 44, True,
                WHITE if dark else SECONDARY, PP_ALIGN.CENTER)

    if subtitle:
        add_textbox(slide, 1.5, 3.8, 10, 1.0, subtitle, 22, False,
                    GRAY if not dark else RGBColor(0xAA, 0xAA, 0xAA),
                    PP_ALIGN.CENTER)

    # Bottom accent
    bar2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                   Inches(5.5), Inches(5.2), Inches(2.3), Inches(0.06))
    bar2.fill.solid()
    bar2.fill.fore_color.rgb = PRIMARY
    bar2.line.fill.background()

    return slide

def make_section_slide(title, session_num=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, PRIMARY)

    # Session badge
    if session_num:
        badge = add_shape(slide, 5.5, 1.8, 2.3, 0.7, WHITE)
        badge_tf = badge.text_frame
        badge_tf.word_wrap = True
        p = badge_tf.paragraphs[0]
        p.text = f"SESI {session_num}"
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = PRIMARY
        p.alignment = PP_ALIGN.CENTER

    add_textbox(slide, 1.5, 2.8, 10, 1.5, title, 40, True,
                WHITE, PP_ALIGN.CENTER)

    # Decorative line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                   Inches(5.5), Inches(4.5), Inches(2.3), Inches(0.06))
    line.fill.solid()
    line.fill.fore_color.rgb = WHITE
    line.line.fill.background()

    return slide

def make_content_slide(title, content_blocks):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, WHITE)

    # Top bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0,
                                  prs.slide_width, Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = PRIMARY
    bar.line.fill.background()

    # Title area
    title_bg = add_shape(slide, 0, 0.06, 13.333, 1.0, LIGHT_BG)
    add_textbox(slide, 0.8, 0.2, 11, 0.8, title, 28, True, SECONDARY)

    y = 1.3
    for block in content_blocks:
        btype = block['type']
        if btype == 'text':
            add_textbox(slide, 0.8, y, 11.5, 0.5, block['content'],
                        18, block.get('bold', False), block.get('color', SECONDARY))
            y += 0.55
        elif btype == 'subtitle':
            add_textbox(slide, 0.8, y, 11.5, 0.6, block['content'],
                        22, True, SECONDARY)
            y += 0.7
        elif btype == 'bullet':
            add_textbox(slide, 1.0, y, 11, 0.45, f"• {block['content']}",
                        16, block.get('bold', False), block.get('color', SECONDARY))
            y += 0.5
        elif btype == 'code':
            code_text = block['content']
            code_lines = code_text.count('\n') + 1
            code_h = max(0.6, min(code_lines * 0.28, 4.5))
            code_bg = add_shape(slide, 0.8, y, 11.5, code_h, CODE_BG)
            txBox = slide.shapes.add_textbox(Inches(1.0), Inches(y + 0.1),
                                              Inches(11.1), Inches(code_h - 0.2))
            tf = txBox.text_frame
            tf.word_wrap = True
            for i, line in enumerate(code_text.split('\n')):
                if i == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = line
                p.font.size = Pt(13)
                p.font.color.rgb = RGBColor(0xA6, 0xE2, 0x2E)
                p.font.name = 'Consolas'
                p.space_after = Pt(2)
            y += code_h + 0.2
        elif btype == 'table':
            headers = block['headers']
            rows = block['rows']
            num_cols = len(headers)
            num_rows = len(rows) + 1
            table_w = min(11.5, num_cols * 2.5)
            col_w = table_w / num_cols
            row_h = 0.45

            table_shape = slide.shapes.add_table(
                num_rows, num_cols,
                Inches(0.8), Inches(y),
                Inches(table_w), Inches(row_h * num_rows))
            table = table_shape.table

            # Header row
            for j, h in enumerate(headers):
                cell = table.cell(0, j)
                cell.text = h
                cell.fill.solid()
                cell.fill.fore_color.rgb = PRIMARY
                for paragraph in cell.text_frame.paragraphs:
                    paragraph.font.size = Pt(13)
                    paragraph.font.bold = True
                    paragraph.font.color.rgb = WHITE
                    paragraph.font.name = 'Segoe UI'

            # Data rows
            for i, row in enumerate(rows):
                for j, val in enumerate(row):
                    cell = table.cell(i + 1, j)
                    cell.text = val
                    if i % 2 == 0:
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = LIGHT_GRAY
                    else:
                        cell.fill.solid()
                        cell.fill.fore_color.rgb = WHITE
                    for paragraph in cell.text_frame.paragraphs:
                        paragraph.font.size = Pt(12)
                        paragraph.font.color.rgb = SECONDARY
                        paragraph.font.name = 'Segoe UI'

            y += row_h * num_rows + 0.3
        elif btype == 'spacer':
            y += block.get('height', 0.3)

    return slide


# ===================== BUILD SLIDES =====================

# Slide 1: Cover
make_title_slide(
    "Workshop Web Design",
    "HTML, CSS, JavaScript & Bootstrap 5\nDurasi: 6 Jam | Peserta Langsung Praktik",
    dark=True
)

# Slide 2: Daftar Isi
make_content_slide("Daftar Isi", [
    {'type': 'text', 'content': 'Sesi 1 — Pendahuluan & Web Design Theory', 'bold': True},
    {'type': 'text', 'content': 'Sesi 2 — HTML Dasar', 'bold': True},
    {'type': 'text', 'content': 'Sesi 3 — CSS Dasar & Web Design Principles', 'bold': True},
    {'type': 'text', 'content': 'Sesi 4 — Layout & Bootstrap 5', 'bold': True},
    {'type': 'text', 'content': 'Sesi 5 — JavaScript Dasar', 'bold': True},
    {'type': 'text', 'content': 'Sesi 6 — Project Practice & Deploy', 'bold': True},
])

# ========== SESI 1 ==========
make_section_slide("Pendahuluan & Web Design Theory", 1)

# Slide 3
make_content_slide("Apa itu Web Design?", [
    {'type': 'text', 'content': 'Proses merancang dan membuat tampilan website yang menarik, fungsional, dan mudah digunakan.', 'bold': True},
    {'type': 'subtitle', 'content': '3 Aspek Utama:'},
    {'type': 'table', 'headers': ['Aspek', 'Fungsi', 'Contoh'],
     'rows': [
         ['Visual Design', 'Tampilan visual (warna, gambar, tipografi)', 'Warna brand, foto hero'],
         ['Interface Design', 'Interaksi user (tombol, form, navigasi)', 'Tombol "Kirim", menu navbar'],
         ['User Experience (UX)', 'Pengalaman pengguna saat menggunakan website', 'Mudah navigasi, cepat muat']
     ]},
])

# Slide 4
make_content_slide("Mengapa Belajar Web Design?", [
    {'type': 'subtitle', 'content': 'Manfaat Belajar Web Design:'},
    {'type': 'bullet', 'content': 'Permintaan tinggi — Banyak perusahaan butuh web developer', 'bold': True},
    {'type': 'bullet', 'content': 'Portofolio online — Tunjukkan karya ke dunia', 'bold': True},
    {'type': 'bullet', 'content': 'Kreativitas tanpa batas — Ekspresikan diri lewat kode', 'bold': True},
    {'type': 'bullet', 'content': 'Bisa remote — Kerja dari mana saja', 'bold': True},
    {'type': 'bullet', 'content': 'Dasar untuk framework lain — React, Vue, Angular', 'bold': True},
    {'type': 'spacer', 'height': 0.3},
    {'type': 'subtitle', 'content': 'Peluang Karir:'},
    {'type': 'table', 'headers': ['Pekerjaan', 'Gaji Rata-rata (IDR)'],
     'rows': [
         ['Frontend Developer', '5-15 juta/bulan'],
         ['UI/UX Designer', '6-12 juta/bulan'],
         ['Web Designer', '4-10 juta/bulan'],
         ['Freelance Web Developer', 'Per project']
     ]},
])

# Slide 5
make_content_slide("3 Teknologi Utama Web", [
    {'type': 'subtitle', 'content': 'HTML, CSS, JavaScript'},
    {'type': 'table', 'headers': ['Teknologi', 'Fungsi', 'Analogi'],
     'rows': [
         ['HTML', 'Struktur & konten', 'Kerangka rumah'],
         ['CSS', 'Tampilan & warna', 'Cat & dekorasi'],
         ['JavaScript', 'Interaktivitas', 'Listrik & mesin']
     ]},
    {'type': 'spacer', 'height': 0.3},
    {'type': 'subtitle', 'content': 'Contoh Implementasi:'},
    {'type': 'code', 'content': 'HTML    → <h1>Halo Dunia</h1>\nCSS     → h1 { color: blue; font-size: 24px; }\nJS      → document.querySelector("h1").style.color = "red";'},
])

# Slide 6
make_content_slide("Tools yang Perlu Disiapkan", [
    {'type': 'subtitle', 'content': '1. Text Editor'},
    {'type': 'bullet', 'content': 'VS Code (gratis) — code.visualstudio.com', 'bold': True},
    {'type': 'subtitle', 'content': '2. Web Browser'},
    {'type': 'bullet', 'content': 'Chrome, Edge, atau Firefox versi terbaru'},
    {'type': 'subtitle', 'content': '3. Live Server (Extension VS Code)'},
    {'type': 'bullet', 'content': 'Auto-reload saat file disimpan'},
    {'type': 'subtitle', 'content': '4. Akun Online'},
    {'type': 'bullet', 'content': 'GitHub — Menyimpan kode', 'bold': True},
    {'type': 'bullet', 'content': 'Vercel — Deploy website gratis', 'bold': True},
])

# Slide 7
make_content_slide("Apa itu Desain Web?", [
    {'type': 'text', 'content': 'Desain web adalah proses merancang dan membuat tampilan website yang menarik, fungsional, dan mudah digunakan.', 'bold': True},
    {'type': 'subtitle', 'content': '3 Aspek Utama:'},
    {'type': 'table', 'headers': ['Aspek', 'Fungsi'],
     'rows': [
         ['Visual Design', 'Tampilan visual (warna, gambar, tipografi)'],
         ['Interface Design', 'Interaksi user (tombol, form, navigasi)'],
         ['User Experience (UX)', 'Pengalaman pengguna saat menggunakan website']
     ]},
])

# Slide 8
make_content_slide("Tujuan Desain Web", [
    {'type': 'table', 'headers': ['Tujuan', 'Penjelasan'],
     'rows': [
         ['Menyampaikan Informasi', 'Website harus bisa menyampaikan pesan dengan jelas'],
         ['Menarik Pengunjung', 'Tampilan menarik agar pengunjung betah'],
         ['Memudahkan Navigasi', 'Pengunjung mudah menemukan apa yang dicari'],
         ['Meningkatkan Kredibilitas', 'Website profesional = dipercaya pengunjung'],
         ['Meningkatkan Konversi', 'Pengunjung melakukan aksi (beli, daftar, hubungi)'],
         ['Responsif', 'Tampil bagus di semua perangkat']
     ]},
])

# Slide 9
make_content_slide("Prinsip Desain Web", [
    {'type': 'subtitle', 'content': '6 Prinsip Dasar:'},
    {'type': 'table', 'headers': ['Prinsip', 'Penjelasan'],
     'rows': [
         ['Balance', 'Keseimbangan elemen visual'],
         ['Contrast', 'Perbedaan untuk penekanan'],
         ['Emphasis', 'Fokus ke elemen penting'],
         ['Movement', 'Pergerakan & alur visual'],
         ['White Space', 'Ruang kosong untuk keseimbangan'],
         ['Unity', 'Konsistensi semua elemen']
     ]},
])

# Slide 10
make_content_slide("Balance (Keseimbangan)", [
    {'type': 'subtitle', 'content': '2 Jenis Keseimbangan:'},
    {'type': 'subtitle', 'content': 'Symmetrical (Simetris)'},
    {'type': 'bullet', 'content': 'Formal, elegan, tradisional'},
    {'type': 'code', 'content': '┌───────────────┐\n│   [Foto]      │\n│   [Teks]      │\n│   [Tombol]    │\n└───────────────┘'},
    {'type': 'subtitle', 'content': 'Asymmetrical (Asimetris)'},
    {'type': 'bullet', 'content': 'Modern, dinamis, menarik'},
    {'type': 'code', 'content': '┌───────────────┐\n│ [Teks]        │\n│          [Foto]│\n│    [Tombol]   │\n└───────────────┘'},
])

# Slide 11
make_content_slide("Contrast (Kontras)", [
    {'type': 'subtitle', 'content': 'Cara Membuat Kontras:'},
    {'type': 'table', 'headers': ['Elemen', 'Cara'],
     'rows': [
         ['Warna', 'Gelap vs Terang, Complementary colors'],
         ['Ukuran', 'Besar vs Kecil, Heading vs Body text'],
         ['Bentuk', 'Bulat vs Kotak, Tombol pill vs square'],
         ['Tekstur', 'Halus vs Kasar, Gradient vs Solid']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Contoh Kontras:'},
    {'type': 'code', 'content': '.heading { color: #1a1a1a; }\n.body-text { color: #666666; }\nh1 { font-size: 48px; }\np { font-size: 16px; }'},
])

# Slide 12
make_content_slide("Emphasis (Penekanan)", [
    {'type': 'text', 'content': 'Fokus Pengunjung ke Elemen Penting', 'bold': True},
    {'type': 'table', 'headers': ['Cara', 'Contoh'],
     'rows': [
         ['Ukuran lebih besar', 'Judul H1 lebih besar dari teks lain'],
         ['Warna mencolok', 'Tombol CTA warna berbeda'],
         ['Posisi strategis', 'Elemen penting di bagian atas'],
         ['White space', 'Beri ruang kosong di sekitar elemen penting']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'code', 'content': '.cta-button {\n  background-color: #e11d48;\n  font-size: 18px;\n  padding: 16px 32px;\n}'},
])

# Slide 13
make_content_slide("White Space (Ruang Kosong)", [
    {'type': 'text', 'content': 'Tanpa White Space vs Dengan White Space', 'bold': True},
    {'type': 'code', 'content': 'TANPA:                          DENGAN:\n┌─────────────────┐            ┌─────────────────┐\n│Judul            │            │                 │\n│TeksTeksTeksTeks │            │    Judul        │\n│TeksTeksTeksTeks │            │                 │\n│TombolGambar     │            │    TeksTeks     │\n└─────────────────┘            │                 │\n                               │    [Tombol]     │\n                               │                 │\n                               └─────────────────┘'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Manfaat White Space:'},
    {'type': 'bullet', 'content': 'Konten lebih mudah dibaca'},
    {'type': 'bullet', 'content': 'Kesan elegan & modern'},
    {'type': 'bullet', 'content': 'Membantu pengunjung fokus'},
    {'type': 'bullet', 'content': 'Layout tidak berantakan'},
])

# Slide 14
make_content_slide("Unity (Kesatuan)", [
    {'type': 'text', 'content': 'Konsistensi di Semua Elemen:', 'bold': True},
    {'type': 'table', 'headers': ['Aspek', 'Penjelasan'],
     'rows': [
         ['Konsistensi Warna', 'Gunakan palette warna yang sama'],
         ['Konsistensi Font', 'Maksimal 2-3 jenis font'],
         ['Konsistensi Spacing', 'Jarak antar elemen konsisten'],
         ['Konsistensi Gaya', 'Semua elemen punya gaya yang seragam']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Contoh Palette Warna:'},
    {'type': 'code', 'content': 'Primary:    #be185d (Pink)\nSecondary:  #1a1a1a (Hitam)\nAccent:     #f3f4f6 (Abu-abu terang)\nText:       #374151 (Abu-abu gelap)'},
])

# Slide 15
make_content_slide("Pengunjung Website", [
    {'type': 'text', 'content': 'Website yang berhasil = Website yang memenuhi kebutuhan pengunjungnya.', 'bold': True},
    {'type': 'subtitle', 'content': 'Pertanyaan untuk Memahami Pengunjung:'},
    {'type': 'table', 'headers': ['Aspek', 'Pertanyaan'],
     'rows': [
         ['Siapa mereka?', 'Usia, jenis kelamin, lokasi, profesi'],
         ['Apa kebutuhan mereka?', 'Mencari informasi, membeli produk, hiburan'],
         ['Bagaimana mereka mengakses?', 'HP, tablet, atau desktop'],
         ['Seberapa cepat internet mereka?', 'Lambat → optimasi kecepatan'],
         ['Apa yang mereka harapkan?', 'Tampilan menarik, mudah digunakan']
     ]},
])

# Slide 16
make_content_slide("Tips Website untuk Pengunjung", [
    {'type': 'table', 'headers': ['Tips', 'Penjelasan'],
     'rows': [
         ['Mobile-First', 'Desain untuk HP dulu, lalu tablet & desktop'],
         ['Fast Loading', 'Optimasi gambar, gunakan CDN'],
         ['Clear Navigation', 'Navigasi mudah dipahami'],
         ['Readable Content', 'Teks mudah dibaca (font cukup besar)'],
         ['Accessible', 'Bisa diakses semua orang (warna, ukuran)'],
         ['Call to Action', 'Tombol yang jelas untuk aksi yang diinginkan']
     ]},
])

# Slide 17
make_content_slide("Color Theory (Teori Warna)", [
    {'type': 'text', 'content': 'Kumpulan aturan dan panduan tentang bagaimana warna berinteraksi dan kombinasi warna yang harmonis.', 'bold': True},
    {'type': 'subtitle', 'content': 'Jenis Warna:'},
    {'type': 'table', 'headers': ['Jenis', 'Penjelasan'],
     'rows': [
         ['Primary', 'Warna dasar (Merah, Biru, Kuning)'],
         ['Secondary', 'Campuran 2 primary (Hijau, Orange, Ungu)'],
         ['Tertiary', 'Campuran primary & secondary'],
         ['Complementary', 'Warna berlawanan di color wheel'],
         ['Analogous', 'Warna bersebelahan di color wheel']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Tools Gratis:'},
    {'type': 'bullet', 'content': 'coolors.co'},
    {'type': 'bullet', 'content': 'colorhunt.com'},
    {'type': 'bullet', 'content': 'adobe.com/colors'},
])

# Slide 18
make_content_slide("Typography (Tipografi)", [
    {'type': 'subtitle', 'content': 'Pemilihan Font untuk Web:'},
    {'type': 'table', 'headers': ['Jenis', 'Contoh', 'Cocok Untuk'],
     'rows': [
         ['Sans-serif', 'Inter, Poppins, Montserrat', 'Modern, bersih, mudah dibaca'],
         ['Serif', 'Playfair, Lora', 'Elegan, formal, magazine'],
         ['Monospace', 'Fira Code, JetBrains Mono', 'Kode, technical']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Tips Typography:'},
    {'type': 'bullet', 'content': 'Maksimal 2-3 jenis font'},
    {'type': 'bullet', 'content': 'Body text minimal 16px'},
    {'type': 'bullet', 'content': 'Line height 1.5 - 1.8'},
    {'type': 'bullet', 'content': 'Gunakan Google Fonts (gratis)'},
])

# Slide 19
make_content_slide("Visual Hierarchy", [
    {'type': 'text', 'content': 'Panduan Mata Pengunjung:', 'bold': True},
    {'type': 'table', 'headers': ['Level', 'Elemen', 'Ukuran'],
     'rows': [
         ['1', 'Judul Utama (H1)', '32-48px'],
         ['2', 'Judul Section (H2)', '24-32px'],
         ['3', 'Sub Judul (H3)', '18-24px'],
         ['4', 'Body Text', '16-18px'],
         ['5', 'Caption/Keterangan', '12-14px']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'code', 'content': 'h1 { font-size: 48px; font-weight: 700; }\nh2 { font-size: 32px; font-weight: 600; }\nh3 { font-size: 24px; font-weight: 600; }\np  { font-size: 16px; font-weight: 400; }'},
])

# Slide 20
make_content_slide("UI/UX Basics", [
    {'type': 'subtitle', 'content': 'UI (User Interface):'},
    {'type': 'text', 'content': 'Tampilan visual yang dilihat dan diinteraksi oleh pengguna.', 'bold': True},
    {'type': 'table', 'headers': ['Aspek UI', 'Penjelasan'],
     'rows': [
         ['Visual', 'Warna, tipografi, gambar'],
         ['Interactive', 'Tombol, form, navigasi'],
         ['Consistent', 'Konsisten di semua halaman']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'UX (User Experience):'},
    {'type': 'text', 'content': 'Pengalaman pengguna saat menggunakan website.', 'bold': True},
    {'type': 'table', 'headers': ['Aspek UX', 'Penjelasan'],
     'rows': [
         ['Usable', 'Mudah digunakan'],
         ['Useful', 'Berguna bagi pengguna'],
         ['Desirable', 'Menarik secara visual'],
         ['Accessible', 'Bisa diakses semua orang']
     ]},
])

# ========== PRAKTIK SESI 1 ==========
make_section_slide("Praktik Sesi 1", 1)

make_content_slide("Praktik: Setup VS Code", [
    {'type': 'subtitle', 'content': 'Langkah Setup:'},
    {'type': 'bullet', 'content': 'Download VS Code — code.visualstudio.com', 'bold': True},
    {'type': 'bullet', 'content': 'Install seperti biasa'},
    {'type': 'bullet', 'content': 'Buka VS Code'},
    {'type': 'bullet', 'content': 'Install Extension: Live Server, HTML CSS Support, Auto Rename Tag'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Buat Folder Project:'},
    {'type': 'code', 'content': 'portfolio/\n├── index.html\n├── assets/\n│   ├── style.css\n│   └── script.js\n└── img/'},
])

make_content_slide("Praktik: Buat File HTML", [
    {'type': 'subtitle', 'content': 'Buat index.html:'},
    {'type': 'code', 'content': '<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n    <title>Portfolio Saya</title>\n  </head>\n  <body>\n    <h1>Halo, Saya Budi</h1>\n    <p>Web Developer</p>\n  </body>\n</html>'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Coba di Browser:'},
    {'type': 'bullet', 'content': 'Klik kanan file → Open with Live Server'},
    {'type': 'bullet', 'content': 'Buka browser di http://127.0.0.1:5500'},
])

# ========== SESI 2 ==========
make_section_slide("HTML Dasar", 2)

make_content_slide("Apa itu HTML?", [
    {'type': 'text', 'content': 'HTML (HyperText Markup Language) — Bahasa markup untuk membuat struktur halaman web.', 'bold': True},
    {'type': 'subtitle', 'content': 'Fungsi HTML:'},
    {'type': 'bullet', 'content': 'Mendefinisikan konten (teks, gambar, link)'},
    {'type': 'bullet', 'content': 'Membuat struktur halaman (header, body, footer)'},
    {'type': 'bullet', 'content': 'Menyematkan file CSS & JavaScript'},
])

make_content_slide("Struktur HTML5", [
    {'type': 'code', 'content': '<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n    <title>Judul Halaman</title>\n  </head>\n  <body>\n    <!-- Konten yang tampil di halaman -->\n  </body>\n</html>'},
    {'type': 'table', 'headers': ['Bagian', 'Fungsi'],
     'rows': [
         ['<!doctype html>', 'Memberi tahu browser ini HTML5'],
         ['<head>', 'Info meta, title, link CSS (tidak tampil)'],
         ['<body>', 'Konten yang terlihat oleh user'],
         ['viewport', 'Agar responsif di HP']
     ]},
])

make_content_slide("Tag & Element", [
    {'type': 'text', 'content': 'Tag adalah perintah HTML yang dibungkus tanda kurung sudut < >.', 'bold': True},
    {'type': 'code', 'content': '<tagname>konten</tagname>'},
    {'type': 'table', 'headers': ['Tag', 'Fungsi', 'Contoh'],
     'rows': [
         ['<h1> - <h6>', 'Heading (judul)', '<h1>Judul Besar</h1>'],
         ['<p>', 'Paragraf', '<p>Isi teks...</p>'],
         ['<a>', 'Link', '<a href="url">Klik</a>'],
         ['<img>', 'Gambar', '<img src="foto.jpg" />'],
         ['<div>', 'Container', '<div>Bagian halaman</div>'],
         ['<span>', 'Inline container', '<span>teks</span>']
     ]},
])

make_content_slide("Attribute", [
    {'type': 'text', 'content': 'Memberikan informasi tambahan pada tag.', 'bold': True},
    {'type': 'code', 'content': '<a href="https://google.com" target="_blank">Google</a>\n<img src="foto.jpg" alt="Foto Profil" width="200" />'},
    {'type': 'table', 'headers': ['Atribut', 'Fungsi'],
     'rows': [
         ['href', 'URL tujuan link'],
         ['src', 'Sumber gambar'],
         ['alt', 'Teks alternatif gambar'],
         ['target="_blank"', 'Buka di tab baru'],
         ['width / height', 'Ukuran elemen'],
         ['class', 'Nama class untuk CSS'],
         ['id', 'ID unik elemen']
     ]},
])

make_content_slide("Semantic HTML", [
    {'type': 'text', 'content': 'Semantic HTML menggunakan tag yang deskriptif — membuat kode lebih mudah dipahami & SEO-friendly.', 'bold': True},
    {'type': 'table', 'headers': ['Tag', 'Fungsi'],
     'rows': [
         ['<header>', 'Bagian atas halaman'],
         ['<nav>', 'Navigasi'],
         ['<main>', 'Konten utama'],
         ['<section>', 'Bagian/pembahasan'],
         ['<article>', 'Artikel independen'],
         ['<aside>', 'Konten sampingan'],
         ['<footer>', 'Bagian bawah halaman']
     ]},
])

make_content_slide("Element Penting", [
    {'type': 'subtitle', 'content': 'Navigasi:'},
    {'type': 'code', 'content': '<nav>\n  <a href="#home">Beranda</a>\n  <a href="#about">Tentang</a>\n  <a href="#portfolio">Portfolio</a>\n</nav>'},
    {'type': 'subtitle', 'content': 'Formulir:'},
    {'type': 'code', 'content': '<form>\n  <input type="text" placeholder="Nama" />\n  <input type="email" placeholder="Email" />\n  <textarea>Pesan</textarea>\n  <button type="submit">Kirim</button>\n</form>'},
])

make_content_slide("List", [
    {'type': 'subtitle', 'content': 'Unordered List (Bullet):'},
    {'type': 'code', 'content': '<ul>\n  <li>HTML</li>\n  <li>CSS</li>\n  <li>JavaScript</li>\n</ul>'},
    {'type': 'subtitle', 'content': 'Ordered List (Numbered):'},
    {'type': 'code', 'content': '<ol>\n  <li>Belajar HTML</li>\n  <li>Belajar CSS</li>\n  <li>Belajar JavaScript</li>\n</ol>'},
])

make_content_slide("Table", [
    {'type': 'code', 'content': '<table>\n  <thead>\n    <tr>\n      <th>Nama</th>\n      <th>Email</th>\n    </tr>\n  </thead>\n  <tbody>\n    <tr>\n      <td>Budi</td>\n      <td>budi@email.com</td>\n    </tr>\n    <tr>\n      <td>Ani</td>\n      <td>ani@email.com</td>\n    </tr>\n  </tbody>\n</table>'},
])

make_content_slide("Media (Gambar & Video)", [
    {'type': 'subtitle', 'content': 'Gambar:'},
    {'type': 'code', 'content': '<img src="foto.jpg" alt="Deskripsi Foto" width="300" />'},
    {'type': 'subtitle', 'content': 'Video:'},
    {'type': 'code', 'content': '<video src="video.mp4" controls width="400"></video>'},
    {'type': 'subtitle', 'content': 'Audio:'},
    {'type': 'code', 'content': '<audio src="audio.mp3" controls></audio>'},
])

make_content_slide("HTML Entities", [
    {'type': 'text', 'content': 'Karakter Khusus:', 'bold': True},
    {'type': 'table', 'headers': ['Entity', 'Tampilan'],
     'rows': [
         ['&amp;', '&'],
         ['&lt;', '<'],
         ['&gt;', '>'],
         ['&nbsp;', 'Spasi'],
         ['&copy;', '©'],
         ['&reg;', '®']
     ]},
])

# ========== PRAKTIK SESI 2 ==========
make_section_slide("Praktik Sesi 2", 2)

make_content_slide("Praktik: Buat Struktur HTML", [
    {'type': 'text', 'content': 'Tambahkan di index.html:', 'bold': True},
    {'type': 'code', 'content': '<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n    <title>Portfolio Saya</title>\n  </head>\n  <body>\n    <nav>\n      <a href="#home">Beranda</a>\n      <a href="#about">Tentang</a>\n      <a href="#portfolio">Portfolio</a>\n      <a href="#contact">Kontak</a>\n    </nav>\n    <section id="home">\n      <h1>Halo, Saya Budi</h1>\n      <p>Web Developer</p>\n    </section>\n    <section id="about">\n      <h2>Tentang Saya</h2>\n      <p>Saya adalah seorang web developer pemula.</p>\n    </section>\n    <section id="portfolio">\n      <h2>Portfolio</h2>\n      <p>Project yang pernah saya buat.</p>\n    </section>\n    <section id="contact">\n      <h2>Kontak</h2>\n      <form>\n        <input type="text" placeholder="Nama" />\n        <input type="email" placeholder="Email" />\n        <textarea placeholder="Pesan"></textarea>\n        <button type="submit">Kirim</button>\n      </form>\n    </section>\n    <footer>\n      <p>&copy; 2026 Budi. All rights reserved.</p>\n    </footer>\n  </body>\n</html>'},
])

# ========== SESI 3 ==========
make_section_slide("CSS Dasar & Web Design Principles", 3)

make_content_slide("Apa itu CSS?", [
    {'type': 'text', 'content': 'CSS (Cascading Style Sheets) — Bahasa untuk mengatur tampilan elemen HTML (warna, ukuran, posisi, dll).', 'bold': True},
    {'type': 'subtitle', 'content': 'Fungsi CSS:'},
    {'type': 'bullet', 'content': 'Mengatur warna teks & background'},
    {'type': 'bullet', 'content': 'Mengatur font & ukuran'},
    {'type': 'bullet', 'content': 'Membuat layout (posisi elemen)'},
    {'type': 'bullet', 'content': 'Menambahkan efek (shadow, transition)'},
    {'type': 'bullet', 'content': 'Membuat website responsif'},
])

make_content_slide("3 Cara Pakai CSS", [
    {'type': 'subtitle', 'content': '1. Inline (langsung di HTML):'},
    {'type': 'code', 'content': '<h1 style="color: blue;">Judul</h1>'},
    {'type': 'subtitle', 'content': '2. Internal (di tag style):'},
    {'type': 'code', 'content': '<style>\n  h1 { color: blue; }\n</style>'},
    {'type': 'subtitle', 'content': '3. External (file terpisah) — REKOMENDASI:'},
    {'type': 'code', 'content': '<link rel="stylesheet" href="style.css" />'},
    {'type': 'text', 'content': 'Tips: Selalu pakai external CSS supaya kode lebih rapi!', 'bold': True},
])

make_content_slide("Selector", [
    {'type': 'text', 'content': 'Selector = Cara Memilih Elemen', 'bold': True},
    {'type': 'table', 'headers': ['Selector', 'Contoh', 'Fungsi'],
     'rows': [
         ['Element', 'h1 { }', 'Semua tag <h1>'],
         ['Class', '.nama-class { }', 'Elemen dengan class tertentu'],
         ['ID', '#nama-id { }', 'Elemen dengan ID tertentu']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'code', 'content': 'h1 { color: black; }       /* Element selector */\n.title { font-size: 24px; } /* Class selector */\n#main-title { color: blue; }/* ID selector */'},
])

make_content_slide("Box Model", [
    {'type': 'text', 'content': 'Setiap Elemen HTML = Sebuah "Kotak"', 'bold': True},
    {'type': 'code', 'content': '┌─────────────────────────┐\n│         MARGIN          │\n│  ┌───────────────────┐  │\n│  │      BORDER       │  │\n│  │  ┌─────────────┐  │  │\n│  │  │   PADDING   │  │  │\n│  │  │  ┌───────┐  │  │  │\n│  │  │  │CONTENT│  │  │  │\n│  │  │  └───────┘  │  │  │\n│  │  └─────────────┘  │  │\n│  └───────────────────┘  │\n└─────────────────────────┘'},
    {'type': 'table', 'headers': ['Bagian', 'Fungsi'],
     'rows': [
         ['Content', 'Isi elemen (teks, gambar)'],
         ['Padding', 'Jarak dalam (content ke border)'],
         ['Border', 'Garis tepi elemen'],
         ['Margin', 'Jarak luar (border ke elemen lain)']
     ]},
])

make_content_slide("Property Umum CSS", [
    {'type': 'subtitle', 'content': 'Typography:'},
    {'type': 'table', 'headers': ['Property', 'Fungsi', 'Contoh'],
     'rows': [
         ['color', 'Warna teks', 'color: #333;'],
         ['font-family', 'Jenis font', 'font-family: Arial;'],
         ['font-size', 'Ukuran font', 'font-size: 16px;'],
         ['font-weight', 'Ketebalan', 'font-weight: bold;'],
         ['text-align', 'Posisi teks', 'text-align: center;'],
         ['line-height', 'Jarak antar baris', 'line-height: 1.6;']
     ]},
    {'type': 'subtitle', 'content': 'Box Model:'},
    {'type': 'table', 'headers': ['Property', 'Fungsi', 'Contoh'],
     'rows': [
         ['margin', 'Jarak luar', 'margin: 20px;'],
         ['padding', 'Jarak dalam', 'padding: 16px;'],
         ['border', 'Garis tepi', 'border: 1px solid #ccc;'],
         ['width', 'Lebar', 'width: 100%;'],
         ['height', 'Tinggi', 'height: auto;']
     ]},
])

make_content_slide("Flexbox", [
    {'type': 'text', 'content': 'Flexbox = Cara Mudah Membuat Layout', 'bold': True},
    {'type': 'code', 'content': '.container {\n  display: flex;\n  justify-content: center;\n  align-items: center;\n  gap: 20px;\n}'},
    {'type': 'table', 'headers': ['Property', 'Fungsi'],
     'rows': [
         ['display: flex', 'Aktifkan flexbox'],
         ['justify-content', 'Posisi horizontal'],
         ['align-items', 'Posisi vertikal'],
         ['flex-direction', 'Arah layout'],
         ['gap', 'Jarak antar item']
     ]},
])

make_content_slide("Responsive Design", [
    {'type': 'text', 'content': 'Membuat Website Tampil Bagus di Semua Layar', 'bold': True},
    {'type': 'code', 'content': '/* Default: Mobile */\n.container { width: 100%; }\n\n/* Tablet */\n@media (min-width: 768px) {\n  .container { width: 75%; margin: 0 auto; }\n}\n\n/* Desktop */\n@media (min-width: 992px) {\n  .container { width: 60%; }\n}'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Breakpoints Umum:'},
    {'type': 'table', 'headers': ['Ukuran', 'Lebar', 'Perangkat'],
     'rows': [
         ['sm', '≥ 576px', 'HP landscape'],
         ['md', '≥ 768px', 'Tablet'],
         ['lg', '≥ 992px', 'Desktop'],
         ['xl', '≥ 1200px', 'Layar besar']
     ]},
])

make_content_slide("Animasi & Transisi", [
    {'type': 'subtitle', 'content': 'Transisi (Transition):'},
    {'type': 'code', 'content': '.btn {\n  background-color: blue;\n  transition: all 0.3s ease;\n}\n.btn:hover {\n  background-color: darkblue;\n  transform: scale(1.05);\n}'},
    {'type': 'table', 'headers': ['Property', 'Fungsi'],
     'rows': [
         ['transition', 'Efek perubahan halus'],
         ['transform', 'Rotasi, scale, translate'],
         ['animation', 'Animasi kompleks']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Contoh Transform:'},
    {'type': 'code', 'content': '.box:hover { transform: translateY(-5px); } /* Geser ke atas */\n.box:hover { transform: rotate(10deg); }    /* Putar */\n.box:hover { transform: scale(1.1); }       /* Perbesar */'},
])

# ========== PRAKTIK SESI 3 ==========
make_section_slide("Praktik Sesi 3", 3)

make_content_slide("Praktik: Buat File CSS", [
    {'type': 'text', 'content': 'Buat assets/style.css:', 'bold': True},
    {'type': 'code', 'content': '/* Reset & Base */\n* { margin: 0; padding: 0; box-sizing: border-box; }\n\nbody {\n  font-family: Arial, sans-serif;\n  line-height: 1.6;\n  color: #333;\n}\n\nh1 { font-size: 48px; margin-bottom: 16px; }\nh2 { font-size: 32px; margin-bottom: 12px; }\np  { font-size: 16px; margin-bottom: 8px; }\n\nnav { padding: 16px; background-color: #f5f5f5; }\nsection { padding: 40px 20px; }\n\ninput, textarea {\n  display: block; width: 100%; padding: 12px;\n  margin-bottom: 12px; border: 1px solid #ccc;\n}\n\nbutton {\n  padding: 12px 24px; background-color: #333;\n  color: white; border: none; cursor: pointer;\n}\n\nfooter {\n  padding: 20px; background-color: #333;\n  color: white; text-align: center;\n}'},
])

make_content_slide("Praktik: Hubungkan CSS", [
    {'type': 'text', 'content': 'Tambahkan di <head> index.html:', 'bold': True},
    {'type': 'code', 'content': '<link rel="stylesheet" href="assets/style.css" />'},
    {'type': 'spacer', 'height': 0.3},
    {'type': 'text', 'content': 'Hasil:', 'bold': True},
    {'type': 'bullet', 'content': 'Teks lebih rapi'},
    {'type': 'bullet', 'content': 'Spacing konsisten'},
    {'type': 'bullet', 'content': 'Form lebih menarik'},
    {'type': 'bullet', 'content': 'Footer gelap'},
])

# ========== SESI 4 ==========
make_section_slide("Layout & Bootstrap 5", 4)

make_content_slide("Jenis-Jenis Layout", [
    {'type': 'table', 'headers': ['Layout', 'Penjelasan', 'Cocok Untuk'],
     'rows': [
         ['Single Column', 'Satu kolom, konten vertikal', 'Blog, portfolio'],
         ['Two Column', 'Dua kolom (sidebar + main)', 'Blog dengan sidebar'],
         ['Grid', 'Beberapa kolom sejajar', 'Gallery, portfolio'],
         ['F-Pattern', 'Pola baca huruf F', 'Website dengan banyak teks'],
         ['Z-Pattern', 'Pola baca huruf Z', 'Landing page, homepage']
     ]},
])

make_content_slide("F-Pattern Layout", [
    {'type': 'text', 'content': 'Pola Baca F:', 'bold': True},
    {'type': 'code', 'content': '┌─────────────────────────┐\n│ ██████████████████████  │  ← Kiri ke kanan (atas)\n│ █████████████████       │\n│ ████████                │  ← Turun & baca lagi\n│ ██████████████████████  │\n│ █████████████████       │\n│ ████████                │  ← Pola huruf "F"\n└─────────────────────────┘'},
    {'type': 'text', 'content': 'Cocok untuk: Website dengan banyak teks, blog, berita', 'bold': True},
])

make_content_slide("Z-Pattern Layout", [
    {'type': 'text', 'content': 'Pola Baca Z:', 'bold': True},
    {'type': 'code', 'content': '┌─────────────────────────┐\n│ ████              ████  │  ← Kiri ke kanan (atas)\n│                         │\n│         ████            │  ← Turun ke tengah\n│                         │\n│ ████              ████  │  ← Kiri ke kanan (bawah)\n└─────────────────────────┘'},
    {'type': 'text', 'content': 'Cocok untuk: Landing page, homepage dengan CTA', 'bold': True},
])

make_content_slide("Apa itu Bootstrap?", [
    {'type': 'text', 'content': 'Framework CSS populer yang bikin desain web lebih cepat & responsif.', 'bold': True},
    {'type': 'subtitle', 'content': 'Kenapa Pakai Bootstrap?'},
    {'type': 'bullet', 'content': 'Grid system — Layout responsif otomatis', 'bold': True},
    {'type': 'bullet', 'content': 'Component siap pakai — Navbar, Card, Button, Modal', 'bold': True},
    {'type': 'bullet', 'content': 'Mobile-first — Dirancang untuk HP dulu', 'bold': True},
    {'type': 'bullet', 'content': 'Gratis & open source', 'bold': True},
    {'type': 'bullet', 'content': 'Dokumentasi lengkap', 'bold': True},
])

make_content_slide("Cara Pakai Bootstrap", [
    {'type': 'text', 'content': 'Via CDN (Content Delivery Network):', 'bold': True},
    {'type': 'code', 'content': '<!-- CSS -->\n<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"\n      rel="stylesheet" />\n\n<!-- JS (di akhir body) -->\n<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js">\n</script>'},
    {'type': 'text', 'content': 'Tips: CSS ditaruh di <head>, JS ditaruh di akhir <body>', 'bold': True},
])

make_content_slide("Grid System", [
    {'type': 'text', 'content': 'Sistem Grid 12 Kolom:', 'bold': True},
    {'type': 'code', 'content': '<div class="container">\n  <div class="row">\n    <div class="col-md-6">Kolom Kiri</div>\n    <div class="col-md-6">Kolom Kanan</div>\n  </div>\n</div>'},
    {'type': 'table', 'headers': ['Class', 'Fungsi'],
     'rows': [
         ['container', 'Wrapper konten di tengah'],
         ['row', 'Baris grid'],
         ['col-md-6', 'Kolom 6/12 (setengah) di tablet'],
         ['col-lg-4', 'Kolom 4/12 (sepertiga) di desktop']
     ]},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Responsive Grid:'},
    {'type': 'code', 'content': '<div class="row">\n  <div class="col-12 col-md-6 col-lg-4">Item 1</div>\n  <div class="col-12 col-md-6 col-lg-4">Item 2</div>\n  <div class="col-12 col-md-12 col-lg-4">Item 3</div>\n</div>'},
])

make_content_slide("Utility Classes", [
    {'type': 'subtitle', 'content': 'Spacing:'},
    {'type': 'table', 'headers': ['Class', 'Fungsi'],
     'rows': [
         ['m-3', 'Margin 3 (semua sisi)'],
         ['p-2', 'Padding 2 (semua sisi)'],
         ['mt-4', 'Margin top 4'],
         ['mb-3', 'Margin bottom 3'],
         ['mx-auto', 'Margin kiri-kanan auto (tengah)']
     ]},
    {'type': 'subtitle', 'content': 'Text:'},
    {'type': 'table', 'headers': ['Class', 'Fungsi'],
     'rows': [
         ['text-center', 'Teks rata tengah'],
         ['text-primary', 'Warna biru'],
         ['fw-bold', 'Font tebal'],
         ['fs-1', 'Font size besar']
     ]},
    {'type': 'subtitle', 'content': 'Display:'},
    {'type': 'table', 'headers': ['Class', 'Fungsi'],
     'rows': [
         ['d-flex', 'Flexbox'],
         ['d-none', 'Sembunyikan elemen'],
         ['d-block', 'Tampilkan sebagai block']
     ]},
])

make_content_slide("Components — Navbar", [
    {'type': 'code', 'content': '<nav class="navbar navbar-expand-lg bg-light">\n  <div class="container">\n    <a class="navbar-brand" href="#">Logo</a>\n    <button class="navbar-toggler" data-bs-toggle="collapse"\n            data-bs-target="#navbarNav">\n      <span class="navbar-toggler-icon"></span>\n    </button>\n    <div class="collapse navbar-collapse" id="navbarNav">\n      <ul class="navbar-nav ms-auto">\n        <li class="nav-item">\n          <a class="nav-link" href="#home">Beranda</a>\n        </li>\n        <li class="nav-item">\n          <a class="nav-link" href="#about">Tentang</a>\n        </li>\n        <li class="nav-item">\n          <a class="nav-link" href="#contact">Kontak</a>\n        </li>\n      </ul>\n    </div>\n  </div>\n</nav>'},
])

make_content_slide("Components — Card", [
    {'type': 'code', 'content': '<div class="card">\n  <img src="foto.jpg" class="card-img-top" alt="Gambar" />\n  <div class="card-body">\n    <h5 class="card-title">Judul Card</h5>\n    <p class="card-text">Deskripsi card di sini.</p>\n    <a href="#" class="btn btn-primary">Selengkapnya</a>\n  </div>\n</div>'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Card Grid:'},
    {'type': 'code', 'content': '<div class="row row-cols-1 row-cols-md-3 g-4">\n  <div class="col"><div class="card h-100">...</div></div>\n  <div class="col"><div class="card h-100">...</div></div>\n  <div class="col"><div class="card h-100">...</div></div>\n</div>'},
])

make_content_slide("Components — Button", [
    {'type': 'code', 'content': '<!-- Basic -->\n<button class="btn btn-primary">Primary</button>\n<button class="btn btn-secondary">Secondary</button>\n<button class="btn btn-success">Success</button>\n<button class="btn btn-danger">Danger</button>\n\n<!-- Outline -->\n<button class="btn btn-outline-primary">Outline Primary</button>\n<button class="btn btn-outline-danger">Outline Danger</button>\n\n<!-- Size -->\n<button class="btn btn-primary btn-sm">Small</button>\n<button class="btn btn-primary btn-lg">Large</button>\n\n<!-- Rounded -->\n<button class="btn btn-primary rounded-pill">Pill Button</button>'},
])

make_content_slide("Components — Form", [
    {'type': 'code', 'content': '<form>\n  <div class="mb-3">\n    <label for="name" class="form-label">Nama</label>\n    <input type="text" class="form-control" id="name" />\n  </div>\n  <div class="mb-3">\n    <label for="email" class="form-label">Email</label>\n    <input type="email" class="form-control" id="email" />\n  </div>\n  <div class="mb-3">\n    <label for="message" class="form-label">Pesan</label>\n    <textarea class="form-control" id="message" rows="4"></textarea>\n  </div>\n  <button type="submit" class="btn btn-primary">Kirim</button>\n</form>'},
])

make_content_slide("Bootstrap Icons", [
    {'type': 'subtitle', 'content': 'Cara Pakai:'},
    {'type': 'code', 'content': '<!-- Tambahkan di <head> -->\n<link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"\n      rel="stylesheet" />\n\n<!-- Gunakan di HTML -->\n<i class="bi bi-house"></i>\n<i class="bi bi-person"></i>\n<i class="bi bi-envelope"></i>\n<i class="bi bi-instagram"></i>'},
    {'type': 'subtitle', 'content': 'Contoh Pemakaian:'},
    {'type': 'code', 'content': '<a href="#"><i class="bi bi-house"></i> Beranda</a>\n<a href="#"><i class="bi bi-envelope"></i> Email</a>\n<button><i class="bi bi-send"></i> Kirim</button>'},
])

# ========== PRAKTIK SESI 4 ==========
make_section_slide("Praktik Sesi 4", 4)

make_content_slide("Praktik: Tambah Bootstrap", [
    {'type': 'text', 'content': 'Tambahkan CDN di <head> index.html:', 'bold': True},
    {'type': 'code', 'content': '<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"\n      rel="stylesheet" />\n<link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"\n      rel="stylesheet" />'},
    {'type': 'text', 'content': 'Tambahkan di akhir <body>:', 'bold': True},
    {'type': 'code', 'content': '<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js">\n</script>'},
])

make_content_slide("Praktik: Buat Navbar Bootstrap", [
    {'type': 'text', 'content': 'Ganti tag <nav> dengan:', 'bold': True},
    {'type': 'code', 'content': '<nav class="navbar navbar-expand-lg bg-light fixed-top">\n  <div class="container">\n    <a class="navbar-brand" href="#home">Portfolio</a>\n    <button class="navbar-toggler" type="button"\n            data-bs-toggle="collapse" data-bs-target="#navbarNav">\n      <span class="navbar-toggler-icon"></span>\n    </button>\n    <div class="collapse navbar-collapse" id="navbarNav">\n      <ul class="navbar-nav ms-auto">\n        <li class="nav-item">\n          <a class="nav-link" href="#home">Beranda</a>\n        </li>\n        <li class="nav-item">\n          <a class="nav-link" href="#about">Tentang</a>\n        </li>\n        <li class="nav-item">\n          <a class="nav-link" href="#portfolio">Portfolio</a>\n        </li>\n        <li class="nav-item">\n          <a class="nav-link" href="#contact">Kontak</a>\n        </li>\n      </ul>\n    </div>\n  </div>\n</nav>'},
])

make_content_slide("Praktik: Buat Hero Section", [
    {'type': 'text', 'content': 'Ganti section #home dengan:', 'bold': True},
    {'type': 'code', 'content': '<section id="home" class="bg-light py-5"\n         style="padding-top: 100px !important">\n  <div class="container">\n    <div class="row align-items-center">\n      <div class="col-lg-6">\n        <h1 class="display-4 fw-bold">Halo, Saya Budi</h1>\n        <h2 class="text-muted mb-4">Web Developer</h2>\n        <p class="fs-5 mb-4">Deskripsi singkat tentang diri kamu.</p>\n        <a href="#contact"\n           class="btn btn-primary btn-lg rounded-pill">\n          Hubungi Saya\n        </a>\n      </div>\n      <div class="col-lg-6 text-center">\n        <img src="https://via.placeholder.com/400"\n             alt="Foto Profil"\n             class="img-fluid rounded-circle" />\n      </div>\n    </div>\n  </div>\n</section>'},
])

# ========== SESI 5 ==========
make_section_slide("JavaScript Dasar", 5)

make_content_slide("Apa itu JavaScript?", [
    {'type': 'text', 'content': 'JavaScript (JS) — Bahasa pemrograman untuk membuat halaman web interaktif & dinamis.', 'bold': True},
    {'type': 'subtitle', 'content': 'Fungsi JavaScript:'},
    {'type': 'bullet', 'content': 'Merespon event (klik, scroll, input)'},
    {'type': 'bullet', 'content': 'Mengubah isi HTML secara dinamis'},
    {'type': 'bullet', 'content': 'Mengirim data ke server (AJAX)'},
    {'type': 'bullet', 'content': 'Membuat animasi & efek visual'},
    {'type': 'bullet', 'content': 'Validasi form'},
])

make_content_slide("Variabel & Tipe Data", [
    {'type': 'text', 'content': 'Menyimpan Data:', 'bold': True},
    {'type': 'code', 'content': '// Variabel\nlet nama = "Budi";       // Bisa diubah\nconst umur = 20;          // Tidak bisa diubah\n\n// Tipe Data\nlet teks = "Hello";       // String\nlet angka = 25;           // Number\nlet benar = true;         // Boolean\nlet array = [1, 2, 3];    // Array\nlet objek = { nama: "Budi" }; // Object'},
    {'type': 'table', 'headers': ['Tipe', 'Fungsi'],
     'rows': [
         ['let', 'Variabel biasa (bisa diubah)'],
         ['const', 'Konstanta (tidak bisa diubah)']
     ]},
])

make_content_slide("Fungsi", [
    {'type': 'text', 'content': 'Fungsi (Function):', 'bold': True},
    {'type': 'code', 'content': '// Deklarasi fungsi\nfunction sapa(nama) {\n  return "Halo, " + nama + "!";\n}\n\n// Arrow function (ES6)\nconst tambah = (a, b) => a + b;\n\n// Pemanggilan\nlet pesan = sapa("Budi");\nlet hasil = tambah(5, 3);\n\nconsole.log(pesan); // "Halo, Budi!"\nconsole.log(hasil); // 8'},
])

make_content_slide("DOM Manipulation", [
    {'type': 'text', 'content': 'DOM (Document Object Model) — Representasi JavaScript dari struktur HTML.', 'bold': True},
    {'type': 'code', 'content': '// Ambil elemen\nconst judul = document.getElementById("main-title");\nconst paragraf = document.querySelector("p");\n\n// Ubah konten\njudul.textContent = "Judul Baru";\njudul.style.color = "red";\n\n// Tambah/hapus class\njudul.classList.add("active");\njudul.classList.remove("hidden");'},
])

make_content_slide("Event Handling", [
    {'type': 'text', 'content': 'Event = Aksi yang Dilakukan User:', 'bold': True},
    {'type': 'code', 'content': '// Klik tombol\ndocument.getElementById("btn").addEventListener("click", function() {\n  alert("Tombol diklik!");\n});\n\n// Input teks\ndocument.getElementById("email").addEventListener("input", function() {\n  console.log(this.value);\n});\n\n// Scroll\nwindow.addEventListener("scroll", function() {\n  console.log("Scroll position:", window.pageYOffset);\n});'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Event Umum:'},
    {'type': 'table', 'headers': ['Event', 'Kapan Terjadi'],
     'rows': [
         ['click', 'Klik elemen'],
         ['input', 'Input berubah'],
         ['submit', 'Form disubmit'],
         ['scroll', 'Halaman di-scroll']
     ]},
])

make_content_slide("Kondisi & Perulangan", [
    {'type': 'subtitle', 'content': 'Kondisi (if-else):'},
    {'type': 'code', 'content': 'let jam = 10;\n\nif (jam < 12) {\n  console.log("Selamat pagi!");\n} else if (jam < 18) {\n  console.log("Selamat siang!");\n} else {\n  console.log("Selamat malam!");\n}'},
    {'type': 'subtitle', 'content': 'Perulangan (Loop):'},
    {'type': 'code', 'content': '// For loop\nfor (let i = 1; i <= 5; i++) {\n  console.log("Angka:", i);\n}\n\n// Array method\nconst buah = ["apel", "mangga", "jeruk"];\nbuah.forEach(function(item) {\n  console.log(item);\n});'},
])

# ========== PRAKTIK SESI 5 ==========
make_section_slide("Praktik Sesi 5", 5)

make_content_slide("Praktik: Buat File JavaScript", [
    {'type': 'text', 'content': 'Buat assets/script.js:', 'bold': True},
    {'type': 'code', 'content': '// Ambil elemen navbar\nconst navbar = document.querySelector(".navbar");\n\n// Event scroll\nwindow.addEventListener("scroll", function() {\n  if (window.pageYOffset > 50) {\n    navbar.classList.add("bg-white", "shadow");\n    navbar.classList.remove("bg-light");\n  } else {\n    navbar.classList.remove("bg-white", "shadow");\n    navbar.classList.add("bg-light");\n  }\n});\n\n// Event klik tombol\nconst tombolKirim = document.querySelector("button[type=\'submit\']");\nif (tombolKirim) {\n  tombolKirim.addEventListener("click", function(e) {\n    e.preventDefault();\n    alert("Pesan berhasil dikirim!");\n  });\n}'},
])

make_content_slide("Praktik: Hubungkan JavaScript", [
    {'type': 'text', 'content': 'Tambahkan di akhir <body> index.html:', 'bold': True},
    {'type': 'code', 'content': '<script src="assets/script.js"></script>'},
    {'type': 'spacer', 'height': 0.3},
    {'type': 'text', 'content': 'Hasil:', 'bold': True},
    {'type': 'bullet', 'content': 'Navbar berubah saat scroll'},
    {'type': 'bullet', 'content': 'Tombol Kirim muncul alert'},
])

# ========== SESI 6 ==========
make_section_slide("Project Practice & Deploy", 6)

make_content_slide("Struktur Folder Final", [
    {'type': 'code', 'content': 'portfolio/\n├── index.html          ← File utama\n├── assets/\n│   ├── style.css       ← CSS kustom\n│   └── script.js       ← JavaScript kustom\n└── img/\n    ├── logo.png\n    └── foto-profil.png'},
])

make_content_slide("Review Kode", [
    {'type': 'text', 'content': 'Checklist Sebelum Deploy:', 'bold': True},
    {'type': 'table', 'headers': ['Cek', 'Status'],
     'rows': [
         ['Semua section sudah ada', '☐'],
         ['Navigasi berfungsi', '☐'],
         ['Form kontak ada', '☐'],
         ['Responsive di HP', '☐'],
         ['Gambar semua tampil', '☐'],
         ['Link tidak broken', '☐']
     ]},
])

make_content_slide("Deploy ke GitHub", [
    {'type': 'text', 'content': 'Upload Kode ke GitHub:', 'bold': True},
    {'type': 'code', 'content': '# 1. Inisialisasi Git\ngit init\ngit add .\ngit commit -m "Portfolio website"\n\n# 2. Push ke GitHub\ngit remote add origin https://github.com/USERNAME/portfolio.git\ngit push -u origin main'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'subtitle', 'content': 'Cara Manual:'},
    {'type': 'bullet', 'content': 'Buka github.com/new'},
    {'type': 'bullet', 'content': 'Bikin repository baru'},
    {'type': 'bullet', 'content': 'Klik "uploading an existing file"'},
    {'type': 'bullet', 'content': 'Drag & drop semua file'},
    {'type': 'bullet', 'content': 'Klik Commit changes'},
])

make_content_slide("Deploy ke Vercel", [
    {'type': 'text', 'content': 'Online-kan Website:', 'bold': True},
    {'type': 'bullet', 'content': 'Daftar di vercel.com pakai akun GitHub', 'bold': True},
    {'type': 'bullet', 'content': 'Klik Add New → Project'},
    {'type': 'bullet', 'content': 'Pilih repository portfolio'},
    {'type': 'bullet', 'content': 'Klik Import'},
    {'type': 'bullet', 'content': 'Konfigurasi: Framework Other, Build & Output kosong'},
    {'type': 'bullet', 'content': 'Klik Deploy'},
    {'type': 'spacer', 'height': 0.2},
    {'type': 'text', 'content': 'Hasil: https://portfolio-nama.vercel.app', 'bold': True, 'color': PRIMARY},
])

make_content_slide("Update Otomatis", [
    {'type': 'text', 'content': 'Workflow Update:', 'bold': True},
    {'type': 'code', 'content': '# 1. Edit file\n# 2. Push ke GitHub\ngit add .\ngit commit -m "Update konten"\ngit push\n\n# 3. Vercel otomatis rebuild & deploy!'},
    {'type': 'text', 'content': 'Tidak perlu setup ulang. Cukup push, langsung update!', 'bold': True},
])

make_content_slide("Tips & Best Practices", [
    {'type': 'table', 'headers': ['Tips'],
     'rows': [
         ['Selalu pakai CDN untuk Bootstrap'],
         ['File CSS kustom ditaruh setelah Bootstrap'],
         ['File JS kustom ditaruh di akhir body'],
         ['Penamaan file huruf kecil, tanpa spasi'],
         ['Test di HP — Pastikan responsif'],
         ['Optimasi gambar untuk kecepatan']
     ]},
])

make_content_slide("Eksplorasi Lanjutan", [
    {'type': 'subtitle', 'content': 'Yang Bisa Ditambahkan:'},
    {'type': 'bullet', 'content': 'Skills Section — Tampilkan keahlian', 'bold': True},
    {'type': 'bullet', 'content': 'Services Section — Layanan yang ditawarkan', 'bold': True},
    {'type': 'bullet', 'content': 'Testimonials — Ulasan dari klien', 'bold': True},
    {'type': 'bullet', 'content': 'Dark Mode — Toggle tema gelap/terang', 'bold': True},
    {'type': 'bullet', 'content': 'Animasi — Pakai library AOS', 'bold': True},
    {'type': 'spacer', 'height': 0.3},
    {'type': 'subtitle', 'content': 'Teknologi Lanjutan:'},
    {'type': 'bullet', 'content': 'React.js — Library UI modern'},
    {'type': 'bullet', 'content': 'Vue.js — Framework progressive'},
    {'type': 'bullet', 'content': 'Next.js — Full-stack React'},
    {'type': 'bullet', 'content': 'Tailwind CSS — Utility-first CSS'},
])

# Slide Penutup
make_title_slide(
    "Terima Kasih!",
    "Workshop Web Design — HTML, CSS, JavaScript & Bootstrap 5\nDurasi: 6 Jam | Peserta Langsung Praktik",
    dark=True
)

# Yang Sudah Dipelajari
make_content_slide("Yang Sudah Dipelajari", [
    {'type': 'bullet', 'content': 'Web Design Theory — Prinsip desain, color theory, typography', 'bold': True},
    {'type': 'bullet', 'content': 'HTML — Struktur & konten halaman web', 'bold': True},
    {'type': 'bullet', 'content': 'CSS — Styling, layout, responsive design', 'bold': True},
    {'type': 'bullet', 'content': 'JavaScript — Interaktivitas & DOM manipulation', 'bold': True},
    {'type': 'bullet', 'content': 'Bootstrap 5 — Framework CSS & components', 'bold': True},
    {'type': 'bullet', 'content': 'Deploy — Online-kan website ke Vercel', 'bold': True},
    {'type': 'spacer', 'height': 0.3},
    {'type': 'subtitle', 'content': 'Langkah Selanjutnya:'},
    {'type': 'bullet', 'content': 'Praktik — Buat website portfolio sendiri'},
    {'type': 'bullet', 'content': 'Eksplorasi — Coba library lain'},
    {'type': 'bullet', 'content': 'Pelajari framework — React, Vue, atau Svelte'},
    {'type': 'bullet', 'content': 'Build project — Terapkan ilmu di project nyata'},
])


# Save
output_path = r'C:\laragon\www\workshop-web-design\Workshop-Web-Design.pptx'
prs.save(output_path)
print(f"✅ PPT berhasil dibuat: {output_path}")
print(f"Total slides: {len(prs.slides)}")
