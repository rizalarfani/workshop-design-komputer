# Workshop Web Design

## HTML, CSS, JavaScript & Bootstrap 5

**Durasi: 6 Jam | Peserta Langsung Praktik**

---

# Daftar Isi

1. **Sesi 1** — Pendahuluan & Web Design Theory
2. **Sesi 2** — HTML Dasar
3. **Sesi 3** — CSS Dasar & Web Design Principles
4. **Sesi 4** — Layout & Bootstrap 5
5. **Sesi 5** — JavaScript Dasar
6. **Sesi 6** — Project Practice & Deploy

---

# Slide 1: Apa itu Web Design?

## Web Design

> Proses merancang dan membuat tampilan website yang **menarik**, **fungsional**, dan **mudah digunakan**.

## 3 Aspek Utama:

| Aspek                    | Fungsi                                       | Contoh                      |
| ------------------------ | -------------------------------------------- | --------------------------- |
| **Visual Design**        | Tampilan visual (warna, gambar, tipografi)   | Warna brand, foto hero      |
| **Interface Design**     | Interaksi user (tombol, form, navigasi)      | Tombol "Kirim", menu navbar |
| **User Experience (UX)** | Pengalaman pengguna saat menggunakan website | Mudah navigasi, cepat muat  |

---

# Slide 2: Mengapa Belajar Web Design?

## Manfaat Belajar Web Design:

- **Permintaan tinggi** — Banyak perusahaan butuh web developer
- **Portofolio online** — Tunjukkan karya ke dunia
- **Kreativitas tanpa batas** — Ekspresikan diri lewat kode
- **Bisa remote** — Kerja dari mana saja
- **Dasar untuk framework lain** — React, Vue, Angular

## Peluang Karir:

| Pekerjaan               | Gaji Rata-rata (IDR) |
| ----------------------- | -------------------- |
| Frontend Developer      | 5-15 juta/bulan      |
| UI/UX Designer          | 6-12 juta/bulan      |
| Web Designer            | 4-10 juta/bulan      |
| Freelance Web Developer | Per project          |

---

# Slide 3: 3 Teknologi Utama Web

## HTML, CSS, JavaScript

| Teknologi      | Fungsi            | Analogi         |
| -------------- | ----------------- | --------------- |
| **HTML**       | Struktur & konten | Kerangka rumah  |
| **CSS**        | Tampilan & warna  | Cat & dekorasi  |
| **JavaScript** | Interaktivitas    | Listrik & mesin |

### Contoh Implementasi:

```
HTML    → <h1>Halo Dunia</h1>
CSS     → h1 { color: blue; font-size: 24px; }
JS      → document.querySelector("h1").style.color = "red";
```

---

# Slide 4: Tools yang Perlu Disiapkan

## 1. Text Editor

- **VS Code** (gratis) — code.visualstudio.com

## 2. Web Browser

- Chrome, Edge, atau Firefox versi terbaru

## 3. Live Server (Extension VS Code)

- Auto-reload saat file disimpan

## 4. Akun Online

- **GitHub** — Menyimpan kode
- **Vercel** — Deploy website gratis

---

# Slide 5: Apa itu Desain Web?

## Definisi

> Desain web adalah proses merancang dan membuat tampilan website yang **menarik**, **fungsional**, dan **mudah digunakan**.

## 3 Aspek Utama:

| Aspek                    | Fungsi                                       |
| ------------------------ | -------------------------------------------- |
| **Visual Design**        | Tampilan visual (warna, gambar, tipografi)   |
| **Interface Design**     | Interaksi user (tombol, form, navigasi)      |
| **User Experience (UX)** | Pengalaman pengguna saat menggunakan website |

---

# Slide 6: Tujuan Desain Web

| Tujuan                        | Penjelasan                                         |
| ----------------------------- | -------------------------------------------------- |
| **Menyampaikan Informasi**    | Website harus bisa menyampaikan pesan dengan jelas |
| **Menarik Pengunjung**        | Tampilan menarik agar pengunjung betah             |
| **Memudahkan Navigasi**       | Pengunjung mudah menemukan apa yang dicari         |
| **Meningkatkan Kredibilitas** | Website profesional = dipercaya pengunjung         |
| **Meningkatkan Konversi**     | Pengunjung melakukan aksi (beli, daftar, hubungi)  |
| **Responsif**                 | Tampil bagus di semua perangkat                    |

---

# Slide 7: Prinsip Desain Web

## 6 Prinsip Dasar:

| Prinsip         | Penjelasan                      |
| --------------- | ------------------------------- |
| **Balance**     | Keseimbangan elemen visual      |
| **Contrast**    | Perbedaan untuk penekanan       |
| **Emphasis**    | Fokus ke elemen penting         |
| **Movement**    | Pergerakan & alur visual        |
| **White Space** | Ruang kosong untuk keseimbangan |
| **Unity**       | Konsistensi semua elemen        |

---

# Slide 8: Balance (Keseimbangan)

## 2 Jenis Keseimbangan:

### Symmetrical (Simetris)

```
┌───────────────┐
│   [Foto]      │
│   [Teks]      │
│   [Tombol]    │
└───────────────┘
```

Formal, elegan, tradisional

### Asymmetrical (Asimetris)

```
┌───────────────┐
│ [Teks]        │
│          [Foto]│
│    [Tombol]   │
└───────────────┘
```

Modern, dinamis, menarik

---

# Slide 9: Contrast (Kontras)

## Cara Membuat Kontras:

| Elemen      | Cara                                  |
| ----------- | ------------------------------------- |
| **Warna**   | Gelap vs Terang, Complementary colors |
| **Ukuran**  | Besar vs Kecil, Heading vs Body text  |
| **Bentuk**  | Bulat vs Kotak, Tombol pill vs square |
| **Tekstur** | Halus vs Kasar, Gradient vs Solid     |

### Contoh Kontras:

```css
/* Kontras Warna */
.heading {
  color: #1a1a1a;
}
.body-text {
  color: #666666;
}

/* Kontras Ukuran */
h1 {
  font-size: 48px;
}
p {
  font-size: 16px;
}
```

---

# Slide 10: Emphasis (Penekanan)

## Fokus Pengunjung ke Elemen Penting

| Cara                   | Contoh                                      |
| ---------------------- | ------------------------------------------- |
| **Ukuran lebih besar** | Judul H1 lebih besar dari teks lain         |
| **Warna mencolok**     | Tombol CTA warna berbeda                    |
| **Posisi strategis**   | Elemen penting di bagian atas               |
| **White space**        | Beri ruang kosong di sekitar elemen penting |

### Contoh Implementasi:

```css
/* Tombol CTA lebih menonjol */
.cta-button {
  background-color: #e11d48;
  font-size: 18px;
  padding: 16px 32px;
}
```

---

# Slide 11: White Space (Ruang Kosong)

## Tanpa White Space vs Dengan White Space:

```
TANPA:                          DENGAN:
┌─────────────────┐            ┌─────────────────┐
│Judul            │            │                 │
│TeksTeksTeksTeks │            │    Judul        │
│TeksTeksTeksTeks │            │                 │
│TombolGambar     │            │    TeksTeks     │
└─────────────────┘            │                 │
                               │    [Tombol]     │
                               │                 │
                               └─────────────────┘
```

### Manfaat White Space:

| Manfaat                   |
| ------------------------- |
| Konten lebih mudah dibaca |
| Kesan elegan & modern     |
| Membantu pengunjung fokus |
| Layout tidak berantakan   |

---

# Slide 12: Unity (Kesatuan)

## Konsistensi di Semua Elemen:

| Aspek                   | Penjelasan                           |
| ----------------------- | ------------------------------------ |
| **Konsistensi Warna**   | Gunakan palette warna yang sama      |
| **Konsistensi Font**    | Maksimal 2-3 jenis font              |
| **Konsistensi Spacing** | Jarak antar elemen konsisten         |
| **Konsistensi Gaya**    | Semua elemen punya gaya yang seragam |

### Contoh Palette Warna:

```
Primary:    #be185d (Pink)
Secondary:  #1a1a1a (Hitam)
Accent:     #f3f4f6 (Abu-abu terang)
Text:       #374151 (Abu-abu gelap)
```

---

# Slide 13: Pengunjung Website

## Kenapa Penting Memahami Pengunjung?

> Website yang berhasil = Website yang memenuhi kebutuhan pengunjungnya.

## Pertanyaan untuk Memahami Pengunjung:

| Aspek                               | Pertanyaan                                 |
| ----------------------------------- | ------------------------------------------ |
| **Siapa mereka?**                   | Usia, jenis kelamin, lokasi, profesi       |
| **Apa kebutuhan mereka?**           | Mencari informasi, membeli produk, hiburan |
| **Bagaimana mereka mengakses?**     | HP, tablet, atau desktop                   |
| **Seberapa cepat internet mereka?** | Lambat → optimasi kecepatan                |
| **Apa yang mereka harapkan?**       | Tampilan menarik, mudah digunakan          |

---

# Slide 14: Tips Website untuk Pengunjung

| Tips                 | Penjelasan                                   |
| -------------------- | -------------------------------------------- |
| **Mobile-First**     | Desain untuk HP dulu, lalu tablet & desktop  |
| **Fast Loading**     | Optimasi gambar, gunakan CDN                 |
| **Clear Navigation** | Navigasi mudah dipahami                      |
| **Readable Content** | Teks mudah dibaca (font cukup besar)         |
| **Accessible**       | Bisa diakses semua orang (warna, ukuran)     |
| **Call to Action**   | Tombol yang jelas untuk aksi yang diinginkan |

---

# Slide 15: Color Theory (Teori Warna)

## Apa itu Color Theory?

> Kumpulan aturan dan panduan tentang bagaimana warna berinteraksi dan kombinasi warna yang harmonis.

## Jenis Warna:

| Jenis             | Penjelasan                               |
| ----------------- | ---------------------------------------- |
| **Primary**       | Warna dasar (Merah, Biru, Kuning)        |
| **Secondary**     | Campuran 2 primary (Hijau, Orange, Ungu) |
| **Tertiary**      | Campuran primary & secondary             |
| **Complementary** | Warna berlawanan di color wheel          |
| **Analogous**     | Warna bersebelahan di color wheel        |

## Tools Gratis:

- coolors.co
- colorhunt.com
- adobe.com/colors

---

# Slide 16: Typography (Tipografi)

## Pemilihan Font untuk Web:

| Jenis          | Contoh                     | Cocok Untuk                  |
| -------------- | -------------------------- | ---------------------------- |
| **Sans-serif** | Inter, Poppins, Montserrat | Modern, bersih, mudah dibaca |
| **Serif**      | Playfair Merah, Lora       | Elegan, formal, magazine     |
| **Monospace**  | Fira Code, JetBrains Mono  | Kode, technical              |

## Tips Typography:

| Tips                          |
| ----------------------------- |
| Maksimal 2-3 jenis font       |
| Body text minimal 16px        |
| Line height 1.5 - 1.8         |
| Gunakan Google Fonts (gratis) |

---

# Slide 17: Visual Hierarchy

## Panduan Mata Pengunjung:

| Level | Elemen             | Ukuran  |
| ----- | ------------------ | ------- |
| 1     | Judul Utama (H1)   | 32-48px |
| 2     | Judul Section (H2) | 24-32px |
| 3     | Sub Judul (H3)     | 18-24px |
| 4     | Body Text          | 16-18px |
| 5     | Caption/Keterangan | 12-14px |

### Contoh Implementasi:

```css
h1 {
  font-size: 48px;
  font-weight: 700;
}
h2 {
  font-size: 32px;
  font-weight: 600;
}
h3 {
  font-size: 24px;
  font-weight: 600;
}
p {
  font-size: 16px;
  font-weight: 400;
}
```

---

# Slide 18: UI/UX Basics

## UI (User Interface):

> Tampilan visual yang dilihat dan diinteraksi oleh pengguna.

| Aspek UI        | Penjelasan                 |
| --------------- | -------------------------- |
| **Visual**      | Warna, tipografi, gambar   |
| **Interactive** | Tombol, form, navigasi     |
| **Consistent**  | Konsisten di semua halaman |

## UX (User Experience):

> Pengalaman pengguna saat menggunakan website.

| Aspek UX       | Penjelasan               |
| -------------- | ------------------------ |
| **Usable**     | Mudah digunakan          |
| **Useful**     | Berguna bagi pengguna    |
| **Desirable**  | Menarik secara visual    |
| **Accessible** | Bisa diakses semua orang |

---

# PRRAKTIK SESI 1

---

# Praktik Sesi 1: Setup VS Code

## Langkah Setup:

1. **Download VS Code** — code.visualstudio.com
2. **Install** seperti biasa
3. **Buka VS Code**
4. **Install Extension:**
   - Live Server (ritwickdey.LiveServer)
   - HTML CSS Support
   - Auto Rename Tag

## Buat Folder Project:

```
portfolio/
├── index.html
├── assets/
│   ├── style.css
│   └── script.js
└── img/
```

---

# Praktik Sesi 1: Buat File HTML

## Buat `index.html`:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Portfolio Saya</title>
  </head>
  <body>
    <h1>Halo, Saya Budi</h1>
    <p>Web Developer</p>
  </body>
</html>
```

## Coba di Browser:

1. Klik kanan file → **Open with Live Server**
2. Buka browser di `http://127.0.0.1:5500`

---

# SELESAI SESI 1

---

# SESI 2: HTML DASAR

---

# Slide 19: Apa itu HTML?

## HTML (HyperText Markup Language)

> Bahasa markup untuk membuat **struktur** halaman web.

### Fungsi HTML:

| Fungsi                                          |
| ----------------------------------------------- |
| Mendefinisikan konten (teks, gambar, link)      |
| Membuat struktur halaman (header, body, footer) |
| Menyematkan file CSS & JavaScript               |

---

# Slide 20: Struktur HTML5

## Struktur Dasar:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Judul Halaman</title>
  </head>
  <body>
    <!-- Konten yang tampil di halaman -->
  </body>
</html>
```

| Bagian            | Fungsi                                    |
| ----------------- | ----------------------------------------- |
| `<!doctype html>` | Memberi tahu browser ini HTML5            |
| `<head>`          | Info meta, title, link CSS (tidak tampil) |
| `<body>`          | Konten yang terlihat oleh user            |
| `viewport`        | Agar responsif di HP                      |

---

# Slide 21: Tag & Element

## Apa itu Tag?

Tag adalah perintah HTML yang dibungkus tanda kurung sudut `< >`.

```html
<tagname>konten</tagname>
```

## Jenis Tag:

| Tag             | Fungsi           | Contoh                      |
| --------------- | ---------------- | --------------------------- |
| `<h1>` - `<h6>` | Heading (judul)  | `<h1>Judul Besar</h1>`      |
| `<p>`           | Paragraf         | `<p>Isi teks...</p>`        |
| `<a>`           | Link             | `<a href="url">Klik</a>`    |
| `<img>`         | Gambar           | `<img src="foto.jpg" />`    |
| `<div>`         | Container        | `<div>Bagian halaman</div>` |
| `<span>`        | Inline container | `<span>teks</span>`         |

---

# Slide 22: Attribute

## Attribute (Atribut)

Memberikan informasi tambahan pada tag.

```html
<a href="https://google.com" target="_blank">Google</a>
<img src="foto.jpg" alt="Foto Profil" width="200" />
```

| Atribut            | Fungsi                 |
| ------------------ | ---------------------- |
| `href`             | URL tujuan link        |
| `src`              | Sumber gambar          |
| `alt`              | Teks alternatif gambar |
| `target="_blank"`  | Buka di tab baru       |
| `width` / `height` | Ukuran elemen          |
| `class`            | nama class untuk CSS   |
| `id`               | ID unik elemen         |

---

# Slide 23: Semantic HTML

## Kenapa Pakai Semantic HTML?

> Semantic HTML menggunakan tag yang **deskriptif** — membuat kode lebih mudah dipahami & SEO-friendly.

| Tag         | Fungsi               |
| ----------- | -------------------- |
| `<header>`  | Bagian atas halaman  |
| `<nav>`     | Navigasi             |
| `<main>`    | Konten utama         |
| `<section>` | Bagian/pembahasan    |
| `<article>` | Artikel independen   |
| `<aside>`   | Konten sampingan     |
| `<footer>`  | Bagian bawah halaman |

---

# Slide 24: Element Penting

## Navigasi:

```html
<nav>
  <a href="#home">Beranda</a>
  <a href="#about">Tentang</a>
  <a href="#portfolio">Portfolio</a>
</nav>
```

## Section:

```html
<section id="home">Konten hero</section>
<section id="about">Tentang saya</section>
```

## Formulir:

```html
<form>
  <input type="text" placeholder="Nama" />
  <input type="email" placeholder="Email" />
  <textarea>Pesan</textarea>
  <button type="submit">Kirim</button>
</form>
```

---

# Slide 25: List

## Jenis List:

### Unordered List (Bullet):

```html
<ul>
  <li>HTML</li>
  <li>CSS</li>
  <li>JavaScript</li>
</ul>
```

### Ordered List (Numbered):

```html
<ol>
  <li>Belajar HTML</li>
  <li>Belajar CSS</li>
  <li>Belajar JavaScript</li>
</ol>
```

---

# Slide 26: Table

## Membuat Tabel:

```html
<table>
  <thead>
    <tr>
      <th>Nama</th>
      <th>Email</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Budi</td>
      <td>budi@email.com</td>
    </tr>
    <tr>
      <td>Ani</td>
      <td>ani@email.com</td>
    </tr>
  </tbody>
</table>
```

---

# Slide 27: Media (Gambar & Video)

## Gambar:

```html
<img src="foto.jpg" alt="Deskripsi Foto" width="300" />
```

## Video:

```html
<video src="video.mp4" controls width="400"></video>
```

## Audio:

```html
<audio src="audio.mp3" controls></audio>
```

---

# Slide 28: HTML Entities

## Karakter Khusus:

| Entity   | Tampilan |
| -------- | -------- |
| `&amp;`  | &        |
| `&lt;`   | <        |
| `&gt;`   | >        |
| `&nbsp;` | Spasi    |
| `&copy;` | ©        |
| `&reg;`  | ®        |

---

# PRAKTIK SESI 2

---

# Praktik Sesi 2: Buat Struktur HTML

## Tambahkan di `index.html`:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Portfolio Saya</title>
  </head>
  <body>
    <!-- Navigasi -->
    <nav>
      <a href="#home">Beranda</a>
      <a href="#about">Tentang</a>
      <a href="#portfolio">Portfolio</a>
      <a href="#contact">Kontak</a>
    </nav>

    <!-- Hero Section -->
    <section id="home">
      <h1>Halo, Saya Budi</h1>
      <p>Web Developer</p>
    </section>

    <!-- About Section -->
    <section id="about">
      <h2>Tentang Saya</h2>
      <p>Saya adalah seorang web developer pemula.</p>
    </section>

    <!-- Portfolio Section -->
    <section id="portfolio">
      <h2>Portfolio</h2>
      <p>Project yang pernah saya buat.</p>
    </section>

    <!-- Contact Section -->
    <section id="contact">
      <h2>Kontak</h2>
      <form>
        <input type="text" placeholder="Nama" />
        <input type="email" placeholder="Email" />
        <textarea placeholder="Pesan"></textarea>
        <button type="submit">Kirim</button>
      </form>
    </section>

    <!-- Footer -->
    <footer>
      <p>&copy; 2026 Budi. All rights reserved.</p>
    </footer>
  </body>
</html>
```

---

# SELESAI SESI 2

---

# SESI 3: CSS DASAR & WEB DESIGN PRINCIPLES

---

# Slide 29: Apa itu CSS?

## CSS (Cascading Style Sheets)

> CSS adalah bahasa untuk mengatur **tampilan** elemen HTML (warna, ukuran, posisi, dll).

### Fungsi CSS:

| Fungsi                                |
| ------------------------------------- |
| Mengatur warna teks & background      |
| Mengatur font & ukuran                |
| Membuat layout (posisi elemen)        |
| Menambahkan efek (shadow, transition) |
| Membuat website responsif             |

---

# Slide 30: 3 Cara Pakai CSS

## 1. Inline (langsung di HTML):

```html
<h1 style="color: blue;">Judul</h1>
```

## 2. Internal (di tag `<style>`):

```html
<style>
  h1 {
    color: blue;
  }
</style>
```

## 3. External (file terpisah) — **Rekomendasi:**

```html
<link rel="stylesheet" href="style.css" />
```

```css
h1 {
  color: blue;
}
```

> **Tips:** Selalu pakai **external CSS** supaya kode lebih rapi!

---

# Slide 31: Selector

## Selector = Cara Memilih Elemen

| Selector | Contoh            | Fungsi                       |
| -------- | ----------------- | ---------------------------- |
| Element  | `h1 { }`          | Semua tag `<h1>`             |
| Class    | `.nama-class { }` | Elemen dengan class tertentu |
| ID       | `#nama-id { }`    | Elemen dengan ID tertentu    |

### Contoh:

```html
<h1 class="title" id="main-title">Judul</h1>
```

```css
h1 {
  color: black;
} /* Element selector */
.title {
  font-size: 24px;
} /* Class selector */
#main-title {
  color: blue;
} /* ID selector */
```

---

# Slide 32: Box Model

## Setiap Elemen HTML = Sebuah "Kotak"

```
┌─────────────────────────┐
│         MARGIN          │
│  ┌───────────────────┐  │
│  │      BORDER       │  │
│  │  ┌─────────────┐  │  │
│  │  │   PADDING   │  │  │
│  │  │  ┌───────┐  │  │  │
│  │  │  │CONTENT│  │  │  │
│  │  │  └───────┘  │  │  │
│  │  └─────────────┘  │  │
│  └───────────────────┘  │
└─────────────────────────┘
```

| Bagian      | Fungsi                             |
| ----------- | ---------------------------------- |
| **Content** | Isi elemen (teks, gambar)          |
| **Padding** | Jarak dalam (content ke border)    |
| **Border**  | Garis tepi elemen                  |
| **Margin**  | Jarak luar (border ke elemen lain) |

---

# Slide 33: Property Umum CSS

## Typography:

| Property      | Fungsi            | Contoh                |
| ------------- | ----------------- | --------------------- |
| `color`       | Warna teks        | `color: #333;`        |
| `font-family` | Jenis font        | `font-family: Arial;` |
| `font-size`   | Ukuran font       | `font-size: 16px;`    |
| `font-weight` | Ketebalan         | `font-weight: bold;`  |
| `text-align`  | Posisi teks       | `text-align: center;` |
| `line-height` | Jarak antar baris | `line-height: 1.6;`   |

## Box Model:

| Property  | Fungsi      | Contoh                    |
| --------- | ----------- | ------------------------- |
| `margin`  | Jarak luar  | `margin: 20px;`           |
| `padding` | Jarak dalam | `padding: 16px;`          |
| `border`  | Garis tepi  | `border: 1px solid #ccc;` |
| `width`   | Lebar       | `width: 100%;`            |
| `height`  | Tinggi      | `height: auto;`           |

---

# Slide 34: Flexbox

## Flexbox = Cara Mudah Membuat Layout

```css
.container {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 20px;
}
```

| Property          | Fungsi            |
| ----------------- | ----------------- |
| `display: flex`   | Aktifkan flexbox  |
| `justify-content` | Posisi horizontal |
| `align-items`     | Posisi vertikal   |
| `flex-direction`  | Arah layout       |
| `gap`             | Jarak antar item  |

### Contoh Pemakaian:

```html
<div class="container">
  <div>Kolom 1</div>
  <div>Kolom 2</div>
  <div>Kolom 3</div>
</div>
```

---

# Slide 35: Responsive Design

## Membuat Website Tampil Bagus di Semua Layar

### Media Query:

```css
/* Default: Mobile */
.container {
  width: 100%;
}

/* Tablet */
@media (min-width: 768px) {
  .container {
    width: 75%;
    margin: 0 auto;
  }
}

/* Desktop */
@media (min-width: 992px) {
  .container {
    width: 60%;
  }
}
```

### Breakpoints Umum:

| Ukuran | Lebar    | Perangkat    |
| ------ | -------- | ------------ |
| `sm`   | ≥ 576px  | HP landscape |
| `md`   | ≥ 768px  | Tablet       |
| `lg`   | ≥ 992px  | Desktop      |
| `xl`   | ≥ 1200px | Layar besar  |

---

# Slide 36: Animasi & Transisi

## Transisi (Transition):

```css
.btn {
  background-color: blue;
  transition: all 0.3s ease;
}

.btn:hover {
  background-color: darkblue;
  transform: scale(1.05);
}
```

| Property     | Fungsi                   |
| ------------ | ------------------------ |
| `transition` | Efek perubahan halus     |
| `transform`  | Rotasi, scale, translate |
| `animation`  | Animasi kompleks         |

### Contoh Transform:

```css
.box:hover {
  transform: translateY(-5px); /* Geser ke atas */
  transform: rotate(10deg); /* Putar */
  transform: scale(1.1); /* Perbesar */
}
```

---

# PRAKTIK SESI 3

---

# Praktik Sesi 3: Buat File CSS

## Buat `assets/style.css`:

```css
/* Reset & Base */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: Arial, sans-serif;
  line-height: 1.6;
  color: #333;
}

/* Typography */
h1 {
  font-size: 48px;
  margin-bottom: 16px;
}
h2 {
  font-size: 32px;
  margin-bottom: 12px;
}
p {
  font-size: 16px;
  margin-bottom: 8px;
}

/* Layout */
nav {
  padding: 16px;
  background-color: #f5f5f5;
}

section {
  padding: 40px 20px;
}

/* Form */
input,
textarea {
  display: block;
  width: 100%;
  padding: 12px;
  margin-bottom: 12px;
  border: 1px solid #ccc;
}

button {
  padding: 12px 24px;
  background-color: #333;
  color: white;
  border: none;
  cursor: pointer;
}

/* Footer */
footer {
  padding: 20px;
  background-color: #333;
  color: white;
  text-align: center;
}
```

---

# Praktik Sesi 3: Hubungkan CSS

## Tambahkan di `<head>` `index.html`:

```html
<link rel="stylesheet" href="assets/style.css" />
```

## Hasil:

- Teks lebih rapi
- Spacing konsisten
- Form lebih menarik
- Footer gelap

---

# SELESAI SESI 3

---

# SESI 4: LAYOUT & BOOTSTRAP 5

---

# Slide 37: Jenis-Jenis Layout

## Jenis Layout Website:

| Layout            | Penjelasan                  | Cocok Untuk                |
| ----------------- | --------------------------- | -------------------------- |
| **Single Column** | Satu kolom, konten vertikal | Blog, portfolio            |
| **Two Column**    | Dua kolom (sidebar + main)  | Blog dengan sidebar        |
| **Grid**          | Beberapa kolom sejajar      | Gallery, portfolio         |
| **F-Pattern**     | Pola baca huruf F           | Website dengan banyak teks |
| **Z-Pattern**     | Pola baca huruf Z           | Landing page, homepage     |

---

# Slide 38: F-Pattern Layout

## Pola Baca F:

```
┌─────────────────────────┐
│ ██████████████████████  │  ← Kiri ke kanan (atas)
│ █████████████████       │
│ ████████                │  ← Turun & baca lagi
│ ██████████████████████  │
│ █████████████████       │
│ ████████                │  ← Pola huruf "F"
└─────────────────────────┘
```

**Cocok untuk:** Website dengan banyak teks, blog, berita

---

# Slide 39: Z-Pattern Layout

## Pola Baca Z:

```
┌─────────────────────────┐
│ ████              ████  │  ← Kiri ke kanan (atas)
│                         │
│         ████            │  ← Turun ke tengah
│                         │
│ ████              ████  │  ← Kiri ke kanan (bawah)
└─────────────────────────┘
```

**Cocok untuk:** Landing page, homepage dengan CTA

---

# Slide 40: Apa itu Bootstrap?

## Bootstrap

> Framework CSS **populer** yang bikin desain web **lebih cepat** & **responsif**.

### Kenapa Pakai Bootstrap?

| Keunggulan                                             |
| ------------------------------------------------------ |
| **Grid system** — Layout responsif otomatis            |
| **Component siap pakai** — Navbar, Card, Button, Modal |
| **Mobile-first** — Dirancang untuk HP dulu             |
| **Gratis & open source**                               |
| **Dokumentasi lengkap**                                |

---

# Slide 41: Cara Pakai Bootstrap

## Via CDN (Content Delivery Network):

```html
<!-- CSS -->
<link
  href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
  rel="stylesheet"
/>

<!-- JS (di akhir body) -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
```

> **Tips:** CSS ditaruh di `<head>`, JS ditaruh di akhir `<body>`

---

# Slide 42: Grid System

## Sistem Grid 12 Kolom:

```html
<div class="container">
  <div class="row">
    <div class="col-md-6">Kolom Kiri</div>
    <div class="col-md-6">Kolom Kanan</div>
  </div>
</div>
```

| Class       | Fungsi                            |
| ----------- | --------------------------------- |
| `container` | Wrapper konten di tengah          |
| `row`       | Baris grid                        |
| `col-md-6`  | Kolom 6/12 (setengah) di tablet   |
| `col-lg-4`  | Kolom 4/12 (sepertiga) di desktop |

### Responsive Grid:

```html
<div class="row">
  <div class="col-12 col-md-6 col-lg-4">Item 1</div>
  <div class="col-12 col-md-6 col-lg-4">Item 2</div>
  <div class="col-12 col-md-12 col-lg-4">Item 3</div>
</div>
```

---

# Slide 43: Utility Classes

## Spacing:

| Class     | Fungsi                          |
| --------- | ------------------------------- |
| `m-3`     | Margin 3 (semua sisi)           |
| `p-2`     | Padding 2 (semua sisi)          |
| `mt-4`    | Margin top 4                    |
| `mb-3`    | Margin bottom 3                 |
| `mx-auto` | Margin kiri-kanan auto (tengah) |

## Text:

| Class          | Fungsi           |
| -------------- | ---------------- |
| `text-center`  | Teks rata tengah |
| `text-primary` | Warna biru       |
| `fw-bold`      | Font tebal       |
| `fs-1`         | Font size besar  |

## Display:

| Class     | Fungsi                  |
| --------- | ----------------------- |
| `d-flex`  | Flexbox                 |
| `d-none`  | Sembunyikan elemen      |
| `d-block` | Tampilkan sebagai block |

---

# Slide 44: Components — Navbar

```html
<nav class="navbar navbar-expand-lg bg-light">
  <div class="container">
    <a class="navbar-brand" href="#">Logo</a>
    <button
      class="navbar-toggler"
      data-bs-toggle="collapse"
      data-bs-target="#navbarNav"
    >
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navbarNav">
      <ul class="navbar-nav ms-auto">
        <li class="nav-item"><a class="nav-link" href="#home">Beranda</a></li>
        <li class="nav-item"><a class="nav-link" href="#about">Tentang</a></li>
        <li class="nav-item"><a class="nav-link" href="#contact">Kontak</a></li>
      </ul>
    </div>
  </div>
</nav>
```

---

# Slide 45: Components — Card

```html
<div class="card">
  <img src="foto.jpg" class="card-img-top" alt="Gambar" />
  <div class="card-body">
    <h5 class="card-title">Judul Card</h5>
    <p class="card-text">Deskripsi card di sini.</p>
    <a href="#" class="btn btn-primary">Selengkapnya</a>
  </div>
</div>
```

### Card Grid:

```html
<div class="row row-cols-1 row-cols-md-3 g-4">
  <div class="col">
    <div class="card h-100">...</div>
  </div>
  <div class="col">
    <div class="card h-100">...</div>
  </div>
  <div class="col">
    <div class="card h-100">...</div>
  </div>
</div>
```

---

# Slide 46: Components — Button

```html
<!-- Basic -->
<button class="btn btn-primary">Primary</button>
<button class="btn btn-secondary">Secondary</button>
<button class="btn btn-success">Success</button>
<button class="btn btn-danger">Danger</button>

<!-- Outline -->
<button class="btn btn-outline-primary">Outline Primary</button>
<button class="btn btn-outline-danger">Outline Danger</button>

<!-- Size -->
<button class="btn btn-primary btn-sm">Small</button>
<button class="btn btn-primary btn-lg">Large</button>

<!-- Rounded -->
<button class="btn btn-primary rounded-pill">Pill Button</button>
```

---

# Slide 47: Components — Form

```html
<form>
  <div class="mb-3">
    <label for="name" class="form-label">Nama</label>
    <input type="text" class="form-control" id="name" />
  </div>
  <div class="mb-3">
    <label for="email" class="form-label">Email</label>
    <input type="email" class="form-control" id="email" />
  </div>
  <div class="mb-3">
    <label for="message" class="form-label">Pesan</label>
    <textarea class="form-control" id="message" rows="4"></textarea>
  </div>
  <button type="submit" class="btn btn-primary">Kirim</button>
</form>
```

---

# Slide 48: Bootstrap Icons

## Cara Pakai:

```html
<!-- Tambahkan di <head> -->
<link
  href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"
  rel="stylesheet"
/>

<!-- Gunakan di HTML -->
<i class="bi bi-house"></i>
<i class="bi bi-person"></i>
<i class="bi bi-envelope"></i>
<i class="bi bi-instagram"></i>
<i class="bi bi-chevron-up"></i>
```

### Contoh Pemakaian:

```html
<a href="#"><i class="bi bi-house"></i> Beranda</a>
<a href="#"><i class="bi bi-envelope"></i> Email</a>
<button><i class="bi bi-send"></i> Kirim</button>
```

---

# PRAKTIK SESI 4

---

# Praktik Sesi 4: Tambah Bootstrap

## Tambahkan CDN di `<head>` `index.html`:

```html
<link
  href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
  rel="stylesheet"
/>
<link
  href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"
  rel="stylesheet"
/>
```

## Tambahkan di akhir `<body>`:

```html
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
```

---

# Praktik Sesi 4: Buat Navbar Bootstrap

## Ganti tag `<nav>` dengan:

```html
<nav class="navbar navbar-expand-lg bg-light fixed-top">
  <div class="container">
    <a class="navbar-brand" href="#home">Portfolio</a>
    <button
      class="navbar-toggler"
      type="button"
      data-bs-toggle="collapse"
      data-bs-target="#navbarNav"
    >
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navbarNav">
      <ul class="navbar-nav ms-auto">
        <li class="nav-item"><a class="nav-link" href="#home">Beranda</a></li>
        <li class="nav-item"><a class="nav-link" href="#about">Tentang</a></li>
        <li class="nav-item">
          <a class="nav-link" href="#portfolio">Portfolio</a>
        </li>
        <li class="nav-item"><a class="nav-link" href="#contact">Kontak</a></li>
      </ul>
    </div>
  </div>
</nav>
```

---

# Praktik Sesi 4: Buat Hero Section

## Ganti section `#home` dengan:

```html
<section id="home" class="bg-light py-5" style="padding-top: 100px !important">
  <div class="container">
    <div class="row align-items-center">
      <div class="col-lg-6">
        <h1 class="display-4 fw-bold">Halo, Saya Budi</h1>
        <h2 class="text-muted mb-4">Web Developer</h2>
        <p class="fs-5 mb-4">Deskripsi singkat tentang diri kamu.</p>
        <a href="#contact" class="btn btn-primary btn-lg rounded-pill"
          >Hubungi Saya</a
        >
      </div>
      <div class="col-lg-6 text-center">
        <img
          src="https://via.placeholder.com/400"
          alt="Foto Profil"
          class="img-fluid rounded-circle"
        />
      </div>
    </div>
  </div>
</section>
```

---

# SELESAI SESI 4

---

# SESI 5: JAVASCRIPT DASAR

---

# Slide 49: Apa itu JavaScript?

## JavaScript (JS)

> Bahasa pemrograman untuk membuat halaman web **interaktif** & **dinamis**.

### Fungsi JavaScript:

| Fungsi                               |
| ------------------------------------ |
| Merespon event (klik, scroll, input) |
| Mengubah isi HTML secara dinamis     |
| Mengirim data ke server (AJAX)       |
| Membuat animasi & efek visual        |
| Validasi form                        |

---

# Slide 50: Variabel & Tipe Data

## Menyimpan Data:

```javascript
// Variabel
let nama = "Budi"; // Bisa diubah
const umur = 20; // Tidak bisa diubah

// Tipe Data
let teks = "Hello"; // String
let angka = 25; // Number
let benar = true; // Boolean
let array = [1, 2, 3]; // Array
let objek = { nama: "Budi" }; // Object
```

| Tipe    | Fungsi                        |
| ------- | ----------------------------- |
| `let`   | Variabel biasa (bisa diubah)  |
| `const` | Konstanta (tidak bisa diubah) |

---

# Slide 51: Fungsi

## Fungsi (Function):

```javascript
// Deklarasi fungsi
function sapa(nama) {
  return "Halo, " + nama + "!";
}

// Arrow function (ES6)
const tambah = (a, b) => a + b;

// Pemanggilan
let pesan = sapa("Budi");
let hasil = tambah(5, 3);

console.log(pesan); // "Halo, Budi!"
console.log(hasil); // 8
```

---

# Slide 52: DOM Manipulation

## DOM (Document Object Model)

> DOM adalah representasi JavaScript dari struktur HTML.

```javascript
// Ambil elemen
const judul = document.getElementById("main-title");
const paragraf = document.querySelector("p");

// Ubah konten
judul.textContent = "Judul Baru";
judul.style.color = "red";

// Tambah/hapus class
judul.classList.add("active");
judul.classList.remove("hidden");
```

---

# Slide 53: Event Handling

## Event = Aksi yang Dilakukan User:

```javascript
// Klik tombol
document.getElementById("btn").addEventListener("click", function () {
  alert("Tombol diklik!");
});

// Input teks
document.getElementById("email").addEventListener("input", function () {
  console.log(this.value);
});

// Scroll
window.addEventListener("scroll", function () {
  console.log("Scroll position:", window.pageYOffset);
});
```

### Event Umum:

| Event    | Kapan Terjadi     |
| -------- | ----------------- |
| `click`  | Klik elemen       |
| `input`  | Input berubah     |
| `submit` | Form disubmit     |
| `scroll` | Halaman di-scroll |

---

# Slide 54: Kondisi & Perulangan

## Kondisi (if-else):

```javascript
let jam = 10;

if (jam < 12) {
  console.log("Selamat pagi!");
} else if (jam < 18) {
  console.log("Selamat siang!");
} else {
  console.log("Selamat malam!");
}
```

## Perulangan (Loop):

```javascript
// For loop
for (let i = 1; i <= 5; i++) {
  console.log("Angka:", i);
}

// Array method
const buah = ["apel", "mangga", "jeruk"];
buah.forEach(function (item) {
  console.log(item);
});
```

---

# PRAKTIK SESI 5

---

# Praktik Sesi 5: Buat File JavaScript

## Buat `assets/script.js`:

```javascript
// Ambil elemen navbar
const navbar = document.querySelector(".navbar");

// Event scroll
window.addEventListener("scroll", function () {
  if (window.pageYOffset > 50) {
    navbar.classList.add("bg-white", "shadow");
    navbar.classList.remove("bg-light");
  } else {
    navbar.classList.remove("bg-white", "shadow");
    navbar.classList.add("bg-light");
  }
});

// Event klik tombol
const tombolKirim = document.querySelector("button[type='submit']");
if (tombolKirim) {
  tombolKirim.addEventListener("click", function (e) {
    e.preventDefault(); // Prevent form submit
    alert("Pesan berhasil dikirim!");
  });
}
```

---

# Praktik Sesi 5: Hubungkan JavaScript

## Tambahkan di akhir `<body>` `index.html`:

```html
<script src="assets/script.js"></script>
```

## Hasil:

- Navbar berubah saat scroll
- Tombol Kirim muncul alert

---

# SELESAI SESI 5

---

# SESI 6: PROJECT PRACTICE & DEPLOY

---

# Slide 55: Struktur Folder Final

## Struktur Folder Project:

```
portfolio/
├── index.html          ← File utama
├── assets/
│   ├── style.css       ← CSS kustom
│   └── script.js       ← JavaScript kustom
└── img/
    ├── logo.png
    └── foto-profil.png
```

---

# Slide 56: Review Kode

## Checklist Sebelum Deploy:

| Cek                     | Status |
| ----------------------- | ------ |
| Semua section sudah ada | ☐      |
| Navigasi berfungsi      | ☐      |
| Form kontak ada         | ☐      |
| Responsive di HP        | ☐      |
| Gambar semua tampil     | ☐      |
| Link tidak broken       | ☐      |

---

# Slide 57: Deploy ke GitHub

## Upload Kode ke GitHub:

```bash
# 1. Inisialisasi Git
git init
git add .
git commit -m "Portfolio website"

# 2. Push ke GitHub
git remote add origin https://github.com/USERNAME/portfolio.git
git push -u origin main
```

### Cara Manual:

1. Buka github.com/new
2. Bikin repository baru
3. Klik "uploading an existing file"
4. Drag & drop semua file
5. Klik **Commit changes**

---

# Slide 58: Deploy ke Vercel

## Online-kan Website:

1. **Daftar** di vercel.com pakai akun GitHub
2. Klik **Add New → Project**
3. **Pilih repository** portfolio
4. Klik **Import**
5. **Konfigurasi:**
   - Framework: `Other`
   - Build Command: _(kosong)_
   - Output Directory: _(kosong)_
6. Klik **Deploy**

### Hasil:

```
https://portfolio-nama.vercel.app
```

---

# Slide 59: Update Otomatis

## Workflow Update:

```bash
# 1. Edit file
# 2. Push ke GitHub
git add .
git commit -m "Update konten"
git push

# 3. Vercel otomatis rebuild & deploy!
```

> Tidak perlu setup ulang. Cukup push, langsung update!

---

# Slide 60: Tips & Best Practices

## Tips Penting:

| Tips                                      |
| ----------------------------------------- |
| Selalu pakai CDN untuk Bootstrap          |
| File CSS kustom ditaruh setelah Bootstrap |
| File JS kustom ditaruh di akhir body      |
| Penamaan file huruf kecil, tanpa spasi    |
| Test di HP — Pastikan responsif           |
| Optimasi gambar untuk kecepatan           |

---

# Slide 61: Eksplorasi Lanjutan

## Yang Bisa Ditambahkan:

| Fitur                                          |
| ---------------------------------------------- |
| **Skills Section** — Tampilkan keahlian        |
| **Services Section** — Layanan yang ditawarkan |
| **Testimonials** — Ulasan dari klien           |
| **Dark Mode** — Toggle tema gelap/terang       |
| **Animasi** — Pakai library AOS                |

## Teknologi Lanjutan:

| Teknologi                        |
| -------------------------------- |
| React.js — Library UI modern     |
| Vue.js — Framework progressive   |
| Next.js — Full-stack React       |
| Tailwind CSS — Utility-first CSS |

---

# Slide 62: Penutup

## Yang Sudah Dipelajari:

✅ **Web Design Theory** — Prinsip desain, color theory, typography
✅ **HTML** — Struktur & konten halaman web
✅ **CSS** — Styling, layout, responsive design
✅ **JavaScript** — Interaktivitas & DOM manipulation
✅ **Bootstrap 5** — Framework CSS & components
✅ **Deploy** — Online-kan website ke Vercel

## Langkah Selanjutnya:

1. **Praktik** — Buat website portfolio sendiri
2. **Eksplorasi** — Coba library lain
3. **Pelajari framework** — React, Vue, atau Svelte
4. **Build project** — Terapkan ilmu di project nyata

---

# TERIMA KASIH!

## Workshop Web Design

### HTML, CSS, JavaScript & Bootstrap 5

**Durasi: 6 Jam | Peserta Langsung Praktik**

---

> Dibuat dengan ❤️ untuk peserta workshop web design.
