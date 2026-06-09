# Tutorial Membuat Website Portfolio dengan Bootstrap 5

> **Untuk siapa tutorial ini?**
> Tutorial ini dibuat untuk pemula yang ingin belajar membuat website portfolio modern, responsif, dan interaktif — **tanpa harus pusing dengan kode yang ribet**. Kita akan pakai **HTML, CSS, JavaScript, dan Bootstrap 5**.

---

## Daftar Isi

- [Bab 1 — Setup Proyek & Struktur HTML Dasar (Navbar, Hero, About, Portfolio, Clients, Blog, Contact, Footer, Back to Top)](#bab-1--setup-proyek--struktur-html-dasar-navbar--hero)
- [Bab 2 — Mempercantik Tampilan dengan CSS](#bab-2--mempercantik-tampilan-dengan-css)
- [Bab 3 — Menambahkan Interaktivitas dengan JavaScript](#bab-3--menambahkan-interaktivitas-dengan-javascript)
- [Bab 4 — Kesimpulan & Cara Deploy Website ke Vercel](#bab-4--kesimpulan--cara-deploy-website-ke-vercel)

---

## Bab 1 — Setup Proyek & Struktur HTML Dasar (Navbar, Hero, About, Portfolio, Clients, Blog, Contact, Footer, Back to Top)

Di bab ini kita akan **bedah** website portfolio yang sudah jadi, lalu pelajari **langkah demi langkah** cara membuatnya dari nol. Fokus bab ini: setup folder, memahami struktur HTML, dan membuat semua section dari Navbar hingga Tombol Back to Top.

### 1.1. Apa Saja yang Akan Kita Buat?

Website portfolio ini punya bagian-bagian utama berikut:

| Bagian             | ID Section     | Fungsi                           |
| ------------------ | -------------- | -------------------------------- |
| Navbar             | `#main-navbar` | Menu navigasi di atas            |
| Hero / Beranda     | `#home`        | Perkenalan diri + foto           |
| Tentang Saya       | `#about`       | Deskripsi singkat + sosial media |
| Portfolio          | `#portfolio`   | Galeri project                   |
| Clients            | `#clients`     | Logo-logo klien                  |
| Blog               | `#blog`        | Tulisan / artikel terbaru        |
| Contact            | `#contact`     | Formulir kontak                  |
| Footer             | —              | Info kontak, kategori, tautan    |
| Tombol Back to Top | `#to-top`      | Tombol naik ke atas              |

### 1.2. Tools yang Perlu Disiapkan

Sebelum mulai, pastikan kamu sudah punya:

1. **Text Editor** — rekomendasi: [VS Code](https://code.visualstudio.com/) (gratis).
2. **Web Browser** — Chrome, Edge, atau Firefox versi terbaru.
3. **Folder proyek** — buat folder baru, contoh: `portfolio-bootstrap`.

### 1.3. Struktur Folder Proyek

Bikin struktur folder seperti ini di dalam folder `portfolio-bootstrap`:

```
portfolio-bootstrap/
├── index.html          ← File utama website
├── assets/
│   ├── style.css       ← File CSS kustom kita
│   └── script.js       ← File JavaScript kustom kita
└── img/
    ├── logo.png        ← Logo navbar
    ├── your-name.png   ← Foto profil di hero
    ├── client/
    │   ├── poltek.png
    │   ├── DPPKBP2PA.png
    │   └── harkat-negeri.png
    └── portfolio/
        ├── 1.png
        ├── 2.png
        ├── 3.png
        ├── 4.png
        ├── 5.png
        └── 6.png
```

> **Tips:** Penamaan file **huruf kecil semua** dan **tanpa spasi** lebih aman untuk web.

### 1.4. Mengenal Struktur Dasar HTML

Buka `index.html`. Di paling atas ada doctype dan tag pembuka HTML:

```html
<!doctype html>
<html lang="en" class="scroll-smooth">
  <head>
    ...
  </head>
  <body>
    ...
  </body>
</html>
```

**Penjelasan tiap baris:**

- `<!doctype html>` — Memberi tahu browser bahwa ini file **HTML5**.
- `<html lang="en">` — Tag root (akar) halaman. `lang="en"` artinya bahasa default Inggris (konten di dalamnya pakai bahasa Indonesia, tidak masalah).
- `class="scroll-smooth"` — Class Bootstrap untuk membuat scroll antar-section jadi halus (animated). Detailnya kita bahas di Bab 2.
- `<head>` — Bagian "kepala" yang **tidak tampil** di halaman, berisi info & sumber daya.
- `<body>` — Bagian "tubuh" yang **tampil** di halaman.

### 1.5. Mengisi Bagian `<head>`

```html
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="X-UA-Compatible" content="IE=edge" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <title>Your Name | Portfolio Bootstrap 5</title>

  <link
    href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
    rel="stylesheet"
  />
  <link
    href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"
    rel="stylesheet"
  />

  <link rel="stylesheet" href="assets/style.css" />
</head>
```

**Penjelasan:**

- **`<meta charset="UTF-8" />`** — Supaya karakter Indonesia (seperti é, ñ) tampil benar.
- **`<meta http-equiv="X-UA-Compatible" content="IE=edge" />`** — Meminta IE (jika ada) pakai versi rendering terbaru.
- **`<meta name="viewport" ...>`** — Penting untuk **responsif** di HP.
- **`<title>`** — Judul tab browser.
- **CSS Bootstrap via CDN** — Kita pakai Bootstrap 5 **tanpa download**, cukup panggil dari internet. CDN = Content Delivery Network.
- **Bootstrap Icons via CDN** — Untuk icon-icon sosial media & UI.
- **`<link rel="stylesheet" href="assets/style.css" />`** — File CSS kustom kita. **Wajib ditaruh setelah Bootstrap**, supaya style kita bisa override Bootstrap.

### 1.6. Membuat Navbar

Section navbar ini berisi menu yang ada di website.
**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</head>` .
3. **Copy** atau **ketik** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</head>` penutup head.

```html
<nav
  id="main-navbar"
  class="navbar navbar-expand-lg navbar-light fixed-top bg-transparent transition"
>
  <div class="container">
    <a class="navbar-brand py-3" href="#home">
      <img src="img/logo.png" alt="BN" width="50" />
    </a>

    <button
      class="navbar-toggler"
      type="button"
      data-bs-toggle="collapse"
      data-bs-target="#navbarNav"
      aria-controls="navbarNav"
      aria-expanded="false"
      aria-label="Toggle navigation"
    >
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse" id="navbarNav">
      <ul class="navbar-nav ms-auto text-center">
        <li class="nav-item mx-2">
          <a class="nav-link active text-dark" href="#home">Beranda</a>
        </li>
        <li class="nav-item mx-2">
          <a class="nav-link text-dark" href="#about">Tentang Saya</a>
        </li>
        <li class="nav-item mx-2">
          <a class="nav-link text-dark" href="#portfolio">Portfolio</a>
        </li>
        <li class="nav-item mx-2">
          <a class="nav-link text-dark" href="#clients">Clients</a>
        </li>
        <li class="nav-item mx-2">
          <a class="nav-link text-dark" href="#blog">Blog</a>
        </li>
        <li class="nav-item mx-2">
          <a class="nav-link text-dark" href="#contact">Contact</a>
        </li>
      </ul>
    </div>
  </div>
</nav>
```

**Bedah class-class pentingnya:**

| Class                      | Fungsi                                                                               |
| -------------------------- | ------------------------------------------------------------------------------------ |
| `navbar`                   | Wajib — mengaktifkan komponen navbar Bootstrap.                                      |
| `navbar-expand-lg`         | Menu collapse (tersembunyi di belakang tombol) di layar kecil (di bawah `lg`/992px). |
| `navbar-light`             | Skema warna terang (teks gelap).                                                     |
| `fixed-top`                | Navbar menempel di atas layar, tidak ikut scroll.                                    |
| `bg-transparent`           | Awalnya transparan (akan diganti solid saat scroll — dibahas di Bab 3).              |
| `container`                | Wrapper Bootstrap untuk konten di tengah dengan padding kiri-kanan.                  |
| `navbar-brand`             | Area logo / nama brand.                                                              |
| `navbar-toggler`           | Tombol hamburger untuk menu di HP.                                                   |
| `collapse navbar-collapse` | Area menu yang bisa collapse.                                                        |
| `navbar-nav`               | List menu navigasi.                                                                  |
| `ms-auto`                  | **M**argin **S**tart **auto** = dorong menu ke kanan.                                |
| `nav-item` & `nav-link`    | Item & link menu.                                                                    |
| `active`                   | Penanda menu yang sedang aktif.                                                      |

**Bedah atribut di tombol hamburger:**

- `data-bs-toggle="collapse"` — Perintah untuk collapse.
- `data-bs-target="#navbarNav"` — Target elemen yang akan dibuka-tutup.
- `aria-*` — Atribut aksesibilitas (penting untuk screen reader).

### 1.7. Membuat Hero Section (Beranda)

Section navbar ini berisi menu yang ada di website.
**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</nav>` .
3. **Copy** atau **ketik** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</nav>` penutup nav.

```html
<section
  id="home"
  class="bg-light py-5 style-hero"
  style="padding-top: 150px !important"
>
  <div class="container">
    <div class="row align-items-center">
      <div class="col-lg-6 mb-5 mb-lg-0">
        <h1 class="fs-5 fw-semibold text-primary-custom mb-2">
          Halo Semua 👋, Saya
          <span class="d-block display-4 fw-bold text-dark mt-1"
            >Your Name</span
          >
        </h1>
        <h2 class="fs-4 fw-medium text-muted mb-4">
          Web Developer |
          <span class="text-dark">IoT Developer</span>
        </h2>
        <p class="fs-5 text-muted mb-5">
          Belajar pemrograman itu mudah dan menyenangkan bukan.
          <span class="fw-bold text-dark">Bukan!</span>
        </p>
        <a
          href="#contact"
          class="btn btn-primary-custom px-4 py-3 rounded-pill fw-semibold"
        >
          Hubungi Saya</a
        >
      </div>
      <div class="col-lg-6 text-center position-relative">
        <div class="d-inline-block position-relative">
          <img
            src="img/your-name.png"
            alt="Your Name"
            class="img-fluid profile-img mx-auto"
            style="max-height: 500px"
          />
        </div>
      </div>
    </div>
  </div>
</section>
```

**Bedah class-class pentingnya:**

| Class                                   | Fungsi                                                                      |
| --------------------------------------- | --------------------------------------------------------------------------- |
| `section` + `id="home"`                 | Section adalah blok besar halaman. `id` jadi target link `#home` di navbar. |
| `bg-light`                              | Background abu-abu sangat terang.                                           |
| `py-5`                                  | **P**adding atas-bawah (sumbu Y) ukuran 5 (3rem).                           |
| `style-hero`                            | Class custom kita (lihat Bab 2).                                            |
| `style="padding-top: 150px !important"` | Override agar konten tidak ketutup navbar `fixed-top`.                      |
| `row align-items-center`                | Baris grid Bootstrap, item rata tengah secara vertikal.                     |
| `col-lg-6`                              | Kolom 6/12 (setengah) di layar `lg` ke atas. Di HP otomatis jadi 1 kolom.   |
| `mb-5 mb-lg-0`                          | **M**argin **b**ottom 5 di HP, 0 di `lg` ke atas.                           |
| `display-4`                             | Ukuran heading super besar (Bootstrap).                                     |
| `fw-semibold` / `fw-bold` / `fw-medium` | **F**ont **W**eight (ketebalan huruf).                                      |
| `text-primary-custom`                   | Class custom warna utama kita (warna pink `#be185d`, lihat Bab 2).          |
| `text-muted`                            | Warna teks abu-abu.                                                         |
| `btn btn-primary-custom`                | Tombol dengan style warna custom kita.                                      |
| `rounded-pill`                          | Bentuk tombol lonjong (pill).                                               |
| `img-fluid`                             | Gambar responsif (tidak akan melebihi parent).                              |
| `profile-img`                           | Class custom untuk styling foto (lihat Bab 2).                              |

### 1.8. Membuat Section "Tentang Saya" (About)

Section ini berisi deskripsi singkat tentang diri kamu dan ikon sosial media.

**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</section>` dari section Hero (`id="home"`).
3. **Copy** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</section>` penutup section Hero.

```html
<section id="about" class="py-5" style="margin-top: 80px; margin-bottom: 80px">
  <div class="container">
    <div class="row">
      <div class="col-lg-6 mb-4 mb-lg-0">
        <h4
          class="fw-bold text-uppercase text-primary-custom mb-3"
          style="font-size: 1.1rem; letter-spacing: 1px"
        >
          Tentang Saya
        </h4>
        <h2 class="fw-bold text-dark mb-4" style="max-width: 450px">
          Yuk, belajar web programming bersama saya!
        </h2>
        <p class="text-muted fs-5">
          Lorem ipsum dolor sit amet, consectetur adipisicing elit. Cum
          similique tempora modi velit exercitationem! Libero, odio.
        </p>
      </div>
      <div class="col-lg-6">
        <h3 class="fw-semibold text-dark mb-3">Mari Berteman</h3>
        <p class="text-muted fs-5 mb-4">
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Tempora
          eligendi, delectus dolor laudantium nobis incidunt repellat est
          reprehenderit!
        </p>
        <div class="d-flex align-items-center">
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-secondary rounded-circle d-flex align-items-center justify-content-center me-2"
            style="width: 40px; height: 40px"
          >
            <i class="bi bi-youtube"></i>
          </a>
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-secondary rounded-circle d-flex align-items-center justify-content-center me-2"
            style="width: 40px; height: 40px"
          >
            <i class="bi bi-instagram"></i>
          </a>
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-secondary rounded-circle d-flex align-items-center justify-content-center me-2"
            style="width: 40px; height: 40px"
          >
            <i class="bi bi-twitter-x"></i>
          </a>
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-secondary rounded-circle d-flex align-items-center justify-content-center"
            style="width: 40px; height: 40px"
          >
            <i class="bi bi-facebook"></i>
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
```

**Yang perlu kamu ganti:**

| Bagian                                        | Ganti dengan                        |
| --------------------------------------------- | ----------------------------------- |
| `Yuk, belajar web programming bersama saya!`  | Judul about kamu                    |
| `Lorem ipsum dolor sit amet...` (kolom kiri)  | Deskripsi singkat tentang diri kamu |
| `Lorem ipsum dolor sit amet...` (kolom kanan) | Ajakan untuk terhubung              |
| `href="#"` di tiap ikon sosial                | URL profil sosial media kamu        |

**Bedah class-class pentingnya:**

| Class                             | Fungsi                                                          |
| --------------------------------- | --------------------------------------------------------------- |
| `py-5`                            | Padding atas-bawah ukuran 5 (3rem).                             |
| `col-lg-6`                        | Kolom 6/12 (setengah) di layar besar. Di HP jadi 1 kolom penuh. |
| `text-uppercase`                  | Membuat teks jadi huruf besar semua (TENTANG SAYA).             |
| `letter-spacing: 1px`             | Jarak antar huruf sedikit lebar (kesan elegan).                 |
| `d-flex align-items-center`       | Flexbox horizontal, item rata tengah vertikal.                  |
| `rounded-circle`                  | Membuat tombol jadi bulat (lingkaran).                          |
| `btn-outline-secondary`           | Tombol outline abu-abu (border saja, tanpa background).         |
| `me-2`                            | Margin-end (kanan) ukuran 2.                                    |
| `bi-youtube`, `bi-instagram`, dll | Icon Bootstrap Icons untuk sosial media.                        |

### 1.9. Membuat Section Portfolio

Section ini menampilkan project-project yang pernah kamu buat dalam bentuk kartu (card) responsif.

**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</section>` dari section About (`id="about"`).
3. **Copy** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</section>` penutup section About.

```html
<section id="portfolio" class="bg-light py-5">
  <div class="container">
    <div class="row justify-content-center text-center mb-5">
      <div class="col-md-8 col-lg-6">
        <h4 class="fw-semibold text-primary-custom mb-2">Portfolio</h4>
        <h2 class="fw-bold text-dark mb-3">Project Yang Pernah Dibuat</h2>
        <p class="text-muted">
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Dignissimos
          distinctio ipsam iusto natus fuga magni aliquam facere nulla doloribus
          sequi maxime, nihil esse eligendi. Eum.
        </p>
      </div>
    </div>

    <div
      class="row row-cols-1 row-cols-md-2 row-cols-xl-3 g-4 justify-content-center"
    >
      <div class="col">
        <div class="card h-100 border-0 shadow-sm rounded">
          <img
            src="img/portfolio/1.png"
            class="card-img-top rounded-top"
            alt="Covid 19"
          />
          <div class="card-body pt-4">
            <h3 class="card-title h5 fw-semibold text-dark">
              Monitoring Covid 19
            </h3>
            <p class="card-text text-muted">Lorem ipsum dolor sit</p>
          </div>
        </div>
      </div>

      <div class="col">
        <div class="card h-100 border-0 shadow-sm rounded">
          <img
            src="img/portfolio/2.png"
            class="card-img-top rounded-top"
            alt="Sikapta"
          />
          <div class="card-body pt-4">
            <h3 class="card-title h5 fw-semibold text-dark">SIKAPTA</h3>
            <p class="card-text text-muted">
              Lorem ipsum dolor sit amet consectetur adipisicing elit.
              Praesentium facere porro doloremque!
            </p>
          </div>
        </div>
      </div>

      <div class="col">
        <div class="card h-100 border-0 shadow-sm rounded">
          <img
            src="img/portfolio/3.png"
            class="card-img-top rounded-top"
            alt="Hardware"
          />
          <div class="card-body pt-4">
            <h3 class="card-title h5 fw-semibold text-dark">Lab Hardware</h3>
            <p class="card-text text-muted">
              Lorem ipsum dolor sit amet consectetur adipisicing elit.
              Praesentium facere porro doloremque!
            </p>
          </div>
        </div>
      </div>

      <div class="col">
        <div class="card h-100 border-0 shadow-sm rounded">
          <img
            src="img/portfolio/4.png"
            class="card-img-top rounded-top"
            alt="Paduka Kencana"
          />
          <div class="card-body pt-4">
            <h3 class="card-title h5 fw-semibold text-dark">Paduka Kencana</h3>
            <p class="card-text text-muted">
              Lorem ipsum dolor sit amet consectetur adipisicing elit.
              Praesentium
            </p>
          </div>
        </div>
      </div>

      <div class="col">
        <div class="card h-100 border-0 shadow-sm rounded">
          <img
            src="img/portfolio/5.png"
            class="card-img-top rounded-top"
            alt="Kursus"
          />
          <div class="card-body pt-4">
            <h3 class="card-title h5 fw-semibold text-dark">Kursus</h3>
            <p class="card-text text-muted">
              Lorem ipsum dolor sit amet consectetur adipisicing elit.
              Praesentium facere porro doloremque!
            </p>
          </div>
        </div>
      </div>

      <div class="col">
        <div class="card h-100 border-0 shadow-sm rounded">
          <img
            src="img/portfolio/6.png"
            class="card-img-top rounded-top"
            alt="IoT"
          />
          <div class="card-body pt-4">
            <h3 class="card-title h5 fw-semibold text-dark">IoT Project</h3>
            <p class="card-text text-muted">
              Lorem ipsum dolor sit amet consectetur adipisicing elit.
              Praesentium facere porro doloremque!
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
```

**Yang perlu kamu ganti:**

| Bagian                                  | Ganti dengan                        |
| --------------------------------------- | ----------------------------------- |
| `Project Yang Pernah Dibuat`            | Judul section portfolio kamu        |
| `Lorem ipsum...` di header              | Deskripsi singkat section portfolio |
| `img/portfolio/1.png` s/d `6.png`       | Path gambar project kamu            |
| `Monitoring Covid 19` s/d `IoT Project` | Nama-nama project kamu              |
| `Lorem ipsum...` di tiap kartu          | Deskripsi singkat tiap project      |

**Tips menambah/menghapus kartu:**

- **Menambah kartu:** Copy blok `<div class="col">...</div>`, lalu paste di bawah kartu terakhir. Ganti gambar dan teks.
- **Menghapus kartu:** Hapus blok `<div class="col">...</div>` yang tidak diperlukan.

**Bedah class-class pentingnya:**

| Class                                    | Fungsi                                                    |
| ---------------------------------------- | --------------------------------------------------------- |
| `bg-light`                               | Background abu-abu sangat terang.                         |
| `justify-content-center`                 | Memusatkan kolom header di tengah.                        |
| `text-center`                            | Teks rata tengah.                                         |
| `row-cols-1 row-cols-md-2 row-cols-xl-3` | Grid responsif: 1 kolom di HP, 2 di tablet, 3 di desktop. |
| `g-4`                                    | Gap (jarak) antar kartu ukuran 4 (1.5rem).                |
| `card`                                   | Komponen kartu Bootstrap.                                 |
| `h-100`                                  | Kartu tinggi penuh (sama rata tingginya).                 |
| `border-0`                               | Tanpa border (garis tepi).                                |
| `shadow-sm`                              | Bayangan kecil.                                           |
| `rounded`                                | Sudut membulat.                                           |
| `card-img-top`                           | Gambar di bagian atas kartu.                              |
| `card-body`                              | Area konten di dalam kartu.                               |
| `card-title`                             | Judul kartu (fungsional untuk aksesibilitas).             |
| `h5`                                     | Ukuran heading ke-5.                                      |

### 1.10. Membuat Section Clients

Section ini menampilkan logo-logo klien yang pernah bekerja sama dengan kamu.

**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</section>` dari section Portfolio (`id="portfolio"`).
3. **Copy** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</section>` penutup section Portfolio.

```html
<section id="clients" class="bg-dark text-white py-5">
  <div class="container my-4">
    <div class="row justify-content-center text-center mb-5">
      <div class="col-md-8 col-lg-6">
        <h4 class="fw-semibold text-primary-custom mb-2">Clients</h4>
        <h2 class="fw-bold text-white mb-3">Yang Pernah Bekerjasama</h2>
        <p class="text-secondary">
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Placeat ullam
          iste exercitationem!
        </p>
      </div>
    </div>

    <div class="row align-items-center justify-content-center text-center g-4">
      <div class="col-6 col-md-3">
        <a
          href="#"
          class="d-block opacity-75 link-light transition bg-white p-3 rounded shadow-sm"
          style="max-width: 140px; margin: 0 auto"
        >
          <img
            src="img/client/poltek.png"
            alt="Poltek Harber"
            class="img-fluid"
          />
        </a>
      </div>
      <div class="col-6 col-md-3">
        <a
          href="#"
          class="d-block opacity-75 link-light transition bg-white p-3 rounded shadow-sm"
          style="max-width: 140px; margin: 0 auto"
        >
          <img
            src="img/client/DPPKBP2PA.png"
            alt="DPPKBP2PA"
            class="img-fluid"
          />
        </a>
      </div>
      <div class="col-6 col-md-3">
        <a
          href="#"
          class="d-block opacity-75 link-light transition bg-white p-3 rounded shadow-sm"
          style="max-width: 140px; margin: 0 auto"
        >
          <img
            src="img/client/harkat-negeri.png"
            alt="Harkat Negeri"
            class="img-fluid"
          />
        </a>
      </div>
    </div>
  </div>
</section>
```

**Yang perlu kamu ganti:**

| Bagian                                          | Ganti dengan                      |
| ----------------------------------------------- | --------------------------------- |
| `Yang Pernah Bekerjasama`                       | Judul section clients kamu        |
| `Lorem ipsum...`                                | Deskripsi singkat section clients |
| `img/client/poltek.png` s/d `harkat-negeri.png` | Path gambar logo klien kamu       |
| `href="#"` di tiap `<a>`                        | URL website klien                 |

**Tips menambah/menghapus logo klien:**

- **Menambah:** Copy blok `<div class="col-6 col-md-3">...</div>`, paste di bawahnya, ganti gambar & URL.
- **Menghapus:** Hapus blok `<div class="col-6 col-md-3">...</div>` yang tidak diperlukan.

**Bedah class-class pentingnya:**

| Class                              | Fungsi                                                                  |
| ---------------------------------- | ----------------------------------------------------------------------- |
| `bg-dark`                          | Background gelap (hitam).                                               |
| `text-white`                       | Teks putih.                                                             |
| `text-secondary`                   | Teks abu-abu (lebih terang dari `text-muted`).                          |
| `col-6 col-md-3`                   | Kolom 6/12 di HP (2 item per baris), 3/12 di tablet (4 item per baris). |
| `opacity-75`                       | Transparansi 75% (sedikit pudar).                                       |
| `link-light`                       | Link berwarna terang (putih).                                           |
| `transition`                       | Efek transisi halus saat hover.                                         |
| `bg-white`                         | Background putih untuk box logo klien.                                  |
| `p-3`                              | Padding semua sisi ukuran 3 (1rem).                                     |
| `shadow-sm`                        | Bayangan kecil.                                                         |
| `max-width: 140px; margin: 0 auto` | Batasi lebar box +居中.                                                 |

### 1.11. Membuat Section Blog

Section ini menampilkan artikel/tulisan terbaru dalam bentuk kartu.

**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</section>` dari section Clients (`id="clients"`).
3. **Copy** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</section>` penutup section Clients.

```html
<section id="blog" class="bg-light py-5">
  <div class="container my-4">
    <div class="row justify-content-center text-center mb-5">
      <div class="col-md-8 col-lg-6">
        <h4 class="fw-semibold text-primary-custom mb-2">Blog</h4>
        <h2 class="fw-bold text-dark mb-3">Tulisan Terkini</h2>
        <p class="text-muted">
          Lorem, ipsum dolor sit amet consectetur adipisicing elit. Culpa,
          distinctio provident. Deleniti, a!
        </p>
      </div>
    </div>

    <div class="row row-cols-1 row-cols-md-2 row-cols-lg-3 g-4">
      <div class="col">
        <div
          class="card h-100 border-0 shadow-sm rounded-top-3 overflow-hidden"
        >
          <img
            src="https://loremflickr.com/600/400/football-club"
            alt="Sepak Bola"
            class="card-img-top w-100 object-fit-cover"
          />
          <div class="card-body p-4">
            <h3 class="h5 fw-semibold mb-3">
              <a
                href="#"
                class="text-decoration-none text-dark link-primary-custom d-block text-truncate"
                >Tips Sepak Bola</a
              >
            </h3>
            <p class="text-muted card-text mb-4">
              Lorem ipsum dolor sit amet consectetur adipisicing elit. Sed,
              mollitia.
            </p>
            <a href="#" class="btn btn-primary-custom btn-sm rounded"
              >Baca Selengkapnya</a
            >
          </div>
        </div>
      </div>
      <div class="col">
        <div
          class="card h-100 border-0 shadow-sm rounded-top-3 overflow-hidden"
        >
          <img
            src="https://loremflickr.com/600/400/car"
            alt="Mobil"
            class="card-img-top w-100 object-fit-cover"
          />
          <div class="card-body p-4">
            <h3 class="h5 fw-semibold mb-3">
              <a
                href="#"
                class="text-decoration-none text-dark link-primary-custom d-block text-truncate"
                >Review Mobil</a
              >
            </h3>
            <p class="text-muted card-text mb-4">
              Lorem ipsum dolor sit amet consectetur adipisicing elit. Tenetur
              labore impedit ex!
            </p>
            <a href="#" class="btn btn-primary-custom btn-sm rounded"
              >Baca Selengkapnya</a
            >
          </div>
        </div>
      </div>
      <div class="col">
        <div
          class="card h-100 border-0 shadow-sm rounded-top-3 overflow-hidden"
        >
          <img
            src="https://loremflickr.com/600/400/hot-coffee"
            alt="Coffee"
            class="card-img-top w-100 object-fit-cover"
          />
          <div class="card-body p-4">
            <h3 class="h5 fw-semibold mb-3">
              <a
                href="#"
                class="text-decoration-none text-dark link-primary-custom d-block text-truncate"
                >Menikmati Secangkir Kopi</a
              >
            </h3>
            <p class="text-muted card-text mb-4">
              Lorem ipsum dolor sit amet consectetur, adipisicing elit. Quas?
            </p>
            <a href="#" class="btn btn-primary-custom btn-sm rounded"
              >Baca Selengkapnya</a
            >
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
```

**Yang perlu kamu ganti:**

| Bagian                                           | Ganti dengan                   |
| ------------------------------------------------ | ------------------------------ |
| `Tulisan Terkini`                                | Judul section blog kamu        |
| `Lorem ipsum...` di header                       | Deskripsi singkat section blog |
| `https://loremflickr.com/...`                    | URL gambar artikel blog kamu   |
| `Tips Sepak Bola` s/d `Menikmati Secangkir Kopi` | Judul-judul artikel kamu       |
| `Lorem ipsum...` di tiap kartu                   | Kutipan singkat artikel        |
| `href="#"` di judul & tombol                     | URL halaman artikel lengkap    |

**Tips menambah/menghapus artikel:**

- **Menambah artikel:** Copy blok `<div class="col">...</div>`, paste di bawahnya, ganti gambar, judul, dan deskripsi.
- **Menghapus artikel:** Hapus blok `<div class="col">...</div>` yang tidak diperlukan.

**Bedah class-class pentingnya:**

| Class                  | Fungsi                                                                 |
| ---------------------- | ---------------------------------------------------------------------- |
| `rounded-top-3`        | Sudut membulat hanya di bagian atas.                                   |
| `overflow-hidden`      | Sembunyikan konten yang meluar (gambar terpotong rapi).                |
| `object-fit-cover`     | Gambar mengisi area tanpa distorsi (seperti `background-size: cover`). |
| `text-truncate`        | Teks yang terlalu panjang akan dipotong dengan `...`.                  |
| `text-decoration-none` | Menghilangkan garis bawah pada link.                                   |
| `link-primary-custom`  | Warna link hover sesuai warna custom pink.                             |
| `btn-sm`               | Tombol lebih kecil.                                                    |
| `p-4`                  | Padding semua sisi ukuran 4 (1.5rem).                                  |
| `mb-3`, `mb-4`         | Margin bawah untuk jarak antar elemen.                                 |

### 1.12. Membuat Section Contact

Section ini berisi formulir kontak agar pengunjung bisa mengirim pesan ke kamu.

**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</section>` dari section Blog (`id="blog"`).
3. **Copy** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</section>` penutup section Blog.

```html
<section
  id="contact"
  class="py-5"
  style="
                padding-top: 80px !important;
                padding-bottom: 80px !important;
            "
>
  <div class="container">
    <div class="row justify-content-center text-center mb-5">
      <div class="col-md-8 col-lg-6">
        <h4 class="fw-semibold text-primary-custom mb-2">Contact</h4>
        <h2 class="fw-bold text-dark mb-3">Hubungi Kami</h2>
        <p class="text-muted">
          Lorem ipsum dolor sit amet consectetur adipisicing elit. Delectus,
          repellendus!
        </p>
      </div>
    </div>

    <div class="row justify-content-center">
      <div class="col-lg-8">
        <form>
          <div class="mb-4">
            <label for="name" class="form-label fw-bold text-primary-custom"
              >Nama</label
            >
            <input
              type="text"
              id="name"
              class="form-control bg-light p-3 border-secondary-subtle"
            />
          </div>
          <div class="mb-4">
            <label for="email" class="form-label fw-bold text-primary-custom"
              >Email</label
            >
            <input
              type="email"
              id="email"
              class="form-control bg-light p-3 border-secondary-subtle"
            />
          </div>
          <div class="mb-4">
            <label for="message" class="form-label fw-bold text-primary-custom"
              >Pesan</label
            >
            <textarea
              id="message"
              class="form-control bg-light p-3 border-secondary-subtle"
              style="height: 130px"
            ></textarea>
          </div>
          <div class="d-grid">
            <button
              type="submit"
              class="btn btn-primary-custom py-3 fw-semibold rounded-pill"
            >
              Kirim
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</section>
```

**Yang perlu kamu ganti:**

| Bagian           | Ganti dengan                      |
| ---------------- | --------------------------------- |
| `Hubungi Kami`   | Judul section contact kamu        |
| `Lorem ipsum...` | Deskripsi singkat section contact |

**Catatan penting tentang form:**
Form ini masih **kosong** (belum ada backend). Artinya saat tombol "Kirim" diklik, tidak akan terjadi apa-apa. Untuk mengaktifkannya, kamu perlu pakai layanan gratis seperti:

- **[Formspree](https://formspree.io)** — Daftar gratis, dapatkan URL form, lalu tambahkan `action="URL_FORMSPREE"` di tag `<form>`.
- **[Web3Forms](https://web3forms.com)** — Sama mudahnya, tinggal daftar dan dapatkan API key.

Contoh mengaktifkan form dengan Formspree:

```html
<form action="https://formspree.io/f/YOUR_FORM_ID" method="POST"></form>
```

**Bedah class-class pentingnya:**

| Class                     | Fungsi                                                        |
| ------------------------- | ------------------------------------------------------------- |
| `form`                    | Tag HTML untuk formulir.                                      |
| `form-label`              | Label input ala Bootstrap (lebih rapi).                       |
| `form-control`            | Style input standar Bootstrap (lebar penuh, padding, border). |
| `bg-light`                | Background terang untuk input.                                |
| `border-secondary-subtle` | Border abu-abu halus.                                         |
| `d-grid`                  | Membuat tombol lebar penuh (menyebar mengisi parent).         |
| `rounded-pill`            | Tombol bentuk lonjong (pill).                                 |

### 1.13. Membuat Footer

Footer adalah bagian paling bawah halaman yang berisi info kontak, tautan, dan hak cipta.

**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</section>` dari section Contact (`id="contact"`).
3. **Copy** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</section>` penutup section Contact.

```html
<footer class="bg-dark text-white-50 pt-5 pb-4">
  <div class="container">
    <div class="row text-md-start">
      <div class="col-md-4 mb-4 font-medium">
        <h2 class="mb-4 fw-bold text-white">Your Name</h2>
        <h3 class="h5 mb-3 fw-bold text-white">Hubungi Kami</h3>
        <p class="mb-1">your.email@example.com</p>
        <p class="mb-1">+6281234567890</p>
        <p class="mb-1">Your office address</p>
        <p class="mb-1">City, Country</p>
      </div>
      <div class="col-md-4 mb-4">
        <h3
          class="h6 mb-4 fw-semibold text-white text-uppercase"
          style="letter-spacing: 1px"
        >
          Kategori Tulisan
        </h3>
        <ul class="list-unstyled">
          <li class="mb-2">
            <a
              href="#"
              class="text-reset text-decoration-none link-primary-custom"
              >Programming</a
            >
          </li>
          <li class="mb-2">
            <a
              href="#"
              class="text-reset text-decoration-none link-primary-custom"
              >Teknologi</a
            >
          </li>
          <li class="mb-2">
            <a
              href="#"
              class="text-reset text-decoration-none link-primary-custom"
              >Gaya Hidup</a
            >
          </li>
        </ul>
      </div>
      <div class="col-md-4 mb-4">
        <h3
          class="h6 mb-4 fw-semibold text-white text-uppercase"
          style="letter-spacing: 1px"
        >
          Tautan
        </h3>
        <ul class="list-unstyled">
          <li class="mb-2">
            <a
              href="#home"
              class="text-reset text-decoration-none link-primary-custom"
              >Beranda</a
            >
          </li>
          <li class="mb-2">
            <a
              href="#about"
              class="text-reset text-decoration-none link-primary-custom"
              >Tentang Saya</a
            >
          </li>
          <li class="mb-2">
            <a
              href="#portfolio"
              class="text-reset text-decoration-none link-primary-custom"
              >Portfolio</a
            >
          </li>
          <li class="mb-2">
            <a
              href="#blog"
              class="text-reset text-decoration-none link-primary-custom"
              >Blog</a
            >
          </li>
          <li class="mb-2">
            <a
              href="#clients"
              class="text-reset text-decoration-none link-primary-custom"
              >Clients</a
            >
          </li>
          <li class="mb-2">
            <a
              href="#contact"
              class="text-reset text-decoration-none link-primary-custom"
              >Contact</a
            >
          </li>
        </ul>
      </div>
    </div>

    <div class="row pt-4 mt-4 border-top border-secondary text-center">
      <div class="col-10 mx-auto">
        <div class="d-flex justify-content-center mb-4">
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-light rounded-circle me-2 d-flex align-items-center justify-content-center"
            style="width: 35px; height: 35px"
            ><i class="bi bi-youtube"></i
          ></a>
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-light rounded-circle me-2 d-flex align-items-center justify-content-center"
            style="width: 35px; height: 35px"
            ><i class="bi bi-instagram"></i
          ></a>
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-light rounded-circle me-2 d-flex align-items-center justify-content-center"
            style="width: 35px; height: 35px"
            ><i class="bi bi-twitter-x"></i
          ></a>
          <a
            href="#"
            target="_blank"
            class="btn btn-outline-light rounded-circle d-flex align-items-center justify-content-center"
            style="width: 35px; height: 35px"
            ><i class="bi bi-facebook"></i
          ></a>
        </div>
        <p class="small text-secondary">
          Dibuat dengan
          <span class="text-danger">❤️</span> oleh
          <a
            href="#"
            target="_blank"
            class="text-decoration-none text-primary-custom fw-bold"
            >Your Name</a
          >, menggunakan
          <a
            href="https://getbootstrap.com"
            target="_blank"
            class="text-decoration-none fw-bold"
            style="color: #7952b3"
            >Bootstrap 5</a
          >.
        </p>
      </div>
    </div>
  </div>
</footer>
```

**Yang perlu kamu ganti:**

| Bagian                                   | Ganti dengan                 |
| ---------------------------------------- | ---------------------------- |
| `Your Name` (kolom pertama)              | Nama kamu                    |
| `your.email@example.com`                 | Email kamu                   |
| `+6281234567890`                         | Nomor telepon kamu           |
| `Your office address`                    | Alamat kamu                  |
| `City, Country`                          | Kota & negara kamu           |
| `Programming`, `Teknologi`, `Gaya Hidup` | Kategori blog kamu           |
| `href="#"` di ikon sosial                | URL profil sosial media kamu |
| `href="#"` di "Your Name" (footer bawah) | URL profil kamu              |

**Bedah class-class pentingnya:**

| Class              | Fungsi                                      |
| ------------------ | ------------------------------------------- |
| `text-white-50`    | Teks putih dengan 50% opacity (agak pudar). |
| `pt-5 pb-4`        | Padding atas 5, bawah 4.                    |
| `text-md-start`    | Teks rata kiri di tablet ke atas.           |
| `list-unstyled`    | Menghapus bullet point dari list.           |
| `text-reset`       | Mengatur ulang warna link ke default.       |
| `border-top`       | Garis border di atas (pemisah).             |
| `border-secondary` | Warna border abu-abu.                       |
| `small`            | Teks lebih kecil.                           |
| `text-danger`      | Warna merah (untuk emoji hati).             |

### 1.14. Membuat Tombol Back to Top

Tombol ini diletakkan di pojok kanan bawah dan muncul saat user scroll ke bawah.

**Langkah-langkah:**

1. Buka file `index.html` di text editor.
2. Cari bagian penutup tag `</footer>`.
3. **Copy** kode di bawah ini:
4. **Paste** tepat **SETELAH** tag `</footer>` dan **SEBELUM** tag `<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>`.

```html
<a href="#home" class="btn btn-primary-custom text-white shadow" id="to-top">
  <i class="bi bi-chevron-up fs-5"></i>
</a>
```

**Posisi yang benar di dalam file `index.html`:**

```html
        </footer>

        <a
            href="#home"
            class="btn btn-primary-custom text-white shadow"
            id="to-top"
        >
            <i class="bi bi-chevron-up fs-5"></i>
        </a>

        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

        <script src="assets/script.js"></script>
    </body>
</html>
```

**Penjelasan:**

| Atribut/Class        | Fungsi                                         |
| -------------------- | ---------------------------------------------- |
| `href="#home"`       | Saat diklik, scroll ke section Hero (`#home`). |
| `btn-primary-custom` | Tombol dengan warna pink custom kita.          |
| `text-white`         | Icon di dalam tombol berwarna putih.           |
| `shadow`             | Bayangan default Bootstrap.                    |
| `id="to-top"`        | ID unik untuk target JavaScript (Bab 3).       |
| `bi-chevron-up`      | Icon panah ke atas (chevron).                  |
| `fs-5`               | Font size ukuran 5.                            |

> **Catatan:** Tombol ini awalnya **tersembunyi** (`display: none` di CSS). JavaScript akan menampilkannya saat user scroll ke bawah (sudah dibahas di Bab 2 & 3).

### 1.15. Cara Membuka & Mengetes Halaman

1. Simpan `index.html`.
2. Klik dua kali file-nya, atau klik kanan → **Open with** → pilih browser.
3. Halaman akan terbuka di `http://localhost/` (jika pakai Laragon) atau langsung di file lokal.

> **Catatan:** Karena kita pakai CDN (file dari internet), pastikan **koneksi internet aktif** saat membuka.

### Ringkasan Bab 1

Di bab ini kamu sudah belajar:

- Struktur folder proyek portfolio.
- Anatomi dasar HTML (`<!doctype>`, `<head>`, `<body>`).
- Memanggil Bootstrap 5 & Bootstrap Icons via CDN.
- Membuat **Navbar** responsif dengan Bootstrap.
- Membuat **Hero section** dengan sistem grid (row + col).
- Membuat **Section Tentang Saya** dengan 2 kolom + ikon sosial media.
- Membuat **Section Portfolio** dengan kartu responsif (grid 1-2-3 kolom).
- Membuat **Section Clients** dengan logo-logo klien.
- Membuat **Section Blog** dengan kartu artikel.
- Membuat **Section Contact** dengan formulir Bootstrap.
- Membuat **Footer** dengan 3 kolom (info, kategori, tautan).
- Membuat **Tombol Back to Top** yang fixed di pojok kanan bawah.

Lanjut ke **Bab 2** untuk mempercantik tampilannya dengan CSS! 👇

---

## Bab 2 — Mempercantik Tampilan dengan CSS

Di bab ini kita akan **mempercantik** tampilan website dengan CSS. File kita: `assets/style.css`. Kita akan pelajari:

- Memilih font (Google Fonts: Inter).
- Warna custom utama (pink `#be185d`).
- Efek navbar transparan → solid saat scroll.
- Styling foto profil.
- Tombol "Back to Top".

### 2.1. Memilih Font: Inter

Website ini pakai font **Inter** (modern, bersih, gampang dibaca). Untuk pakainya:

1. Buka [fonts.google.com](https://fonts.google.com/specimen/Inter).
2. Pilih gaya yang kamu mau (contoh: 400, 500, 600, 700).
3. Salin link `<link>` ke bagian `<head>` `index.html`:

```html
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link
  href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
  rel="stylesheet"
/>
```

4. Pakai di CSS:

```css
body {
  font-family: "Inter", sans-serif;
}
```

Artinya: pakai font **Inter** di seluruh body, kalau tidak ada, fallback ke font sans-serif default.

### 2.2. Smooth Scroll

Tambahkan ini ke `style.css`:

```css
.scroll-smooth {
  scroll-behavior: smooth;
  scroll-padding-top: 80px;
}
```

**Penjelasan:**

- `scroll-behavior: smooth` — Saat klik link `#about`, halaman scroll turun **halus**, bukan langsung lompat.
- `scroll-padding-top: 80px` — Supaya section yang dituju tidak ketutup navbar (tinggi navbar ≈ 80px).

Class `scroll-smooth` sudah kita pasang di tag `<html>` (lihat Bab 1).

### 2.3. Efek Navbar Transparan → Solid

Awalnya navbar `bg-transparent` (transparan). Saat user scroll ke bawah, kita mau navbar berubah jadi **putih semi-transparan + blur**. Class `navbar-fixed` kita tambahkan via JavaScript (Bab 3), tapi style-nya kita tulis di sini:

```css
.navbar-fixed {
  background-color: rgba(255, 255, 255, 0.7) !important;
  backdrop-filter: blur(8px);
  border-bottom: 1px solid rgba(0, 0, 0, 0.1);
}
```

**Penjelasan:**

- `rgba(255, 255, 255, 0.7)` — Putih dengan 70% opacity.
- `backdrop-filter: blur(8px)` — Efek **glassmorphism** (kaca buram di belakang navbar).
- `border-bottom` — Garis tipis di bawah navbar.
- `!important` — Memaksa class ini menang dari `bg-transparent` Bootstrap.

### 2.4. Styling Foto Profil

```css
.blob-bg {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  z-index: 1;
}
.profile-img {
  position: relative;
  z-index: 2;
}
```

**Penjelasan:**

- `.blob-bg` — Untuk elemen dekoratif **di belakang foto** (misal: blob/lingkaran warna). `z-index: 1` menaruh di bawah.
- `.profile-img` — Foto profil di atas blob. `z-index: 2` menaruh di atas.

> **Cara pakai di HTML:** Bungkus foto dengan `<div class="d-inline-block position-relative">`, lalu tambahkan elemen blob di dalamnya. (Sudah ada di Hero section kita — tinggal tambah elemen blob sesuai kreativitasmu.)

### 2.5. Tombol Back to Top

```css
#to-top {
  position: fixed;
  bottom: 20px;
  right: 20px;
  z-index: 9999;
  width: 50px;
  height: 50px;
  display: none;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
}
```

**Penjelasan:**

- `position: fixed` — Tombol **menempel** di pojok kanan bawah, walaupun halaman di-scroll.
- `bottom: 20px; right: 20px` — Jarak 20px dari pojok.
- `z-index: 9999` — Pasti di atas semua elemen.
- `display: none` — Awalnya **tersembunyi**. JavaScript (Bab 3) akan menampilkan saat scroll.
- `border-radius: 50%` — Bentuk bulat.

### 2.6. Warna Custom Utama: Pink `#be185d`

Bootstrap punya warna primary **biru** bawaan. Kita override dengan warna **pink magenta** agar sesuai brand:

```css
.text-primary-custom {
  color: #be185d !important;
}
.bg-primary-custom {
  background-color: #be185d !important;
}
.btn-primary-custom {
  background-color: #be185d !important;
  border-color: #be185d !important;
  color: white !important;
}
.btn-primary-custom:hover {
  opacity: 0.9;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
}
```

**Penjelasan:**

- `.text-primary-custom` — Untuk teks warna pink.
- `.bg-primary-custom` — Untuk background pink.
- `.btn-primary-custom` — Untuk tombol pink.
- `:hover` — Saat di-hover, tombol jadi sedikit transparan + ada bayangan.

### 2.7. File `style.css` Lengkap

Berikut ringkasan isi `assets/style.css` kita:

```css
body {
  font-family: "Inter", sans-serif;
}

.scroll-smooth {
  scroll-behavior: smooth;
  scroll-padding-top: 80px;
}

.navbar-fixed {
  background-color: rgba(255, 255, 255, 0.7) !important;
  backdrop-filter: blur(8px);
  border-bottom: 1px solid rgba(0, 0, 0, 0.1);
}

.blob-bg {
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  z-index: 1;
}
.profile-img {
  position: relative;
  z-index: 2;
}

#to-top {
  position: fixed;
  bottom: 20px;
  right: 20px;
  z-index: 9999;
  width: 50px;
  height: 50px;
  display: none;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
}

.text-primary-custom {
  color: #be185d !important;
}
.bg-primary-custom {
  background-color: #be185d !important;
}
.btn-primary-custom {
  background-color: #be185d !important;
  border-color: #be185d !important;
  color: white !important;
}
.btn-primary-custom:hover {
  opacity: 0.9;
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
}
```

### 2.8. Cara Menghubungkan CSS ke HTML

Pastikan di `<head>` `index.html` ada baris ini **setelah** Bootstrap:

```html
<link rel="stylesheet" href="assets/style.css" />
```

### Ringkasan Bab 2

Kamu sudah belajar:

- Memanggil & menggunakan Google Fonts (Inter).
- Efek smooth scroll dan scroll-padding.
- Efek glassmorphism navbar dengan `backdrop-filter`.
- `z-index` & `position` untuk layering elemen.
- Override warna Bootstrap dengan warna kustom pink `#be185d`.
- Styling tombol "Back to Top" fixed.

Lanjut ke **Bab 3** untuk menambahkan JavaScript! 🚀

---

## Bab 3 — Menambahkan Interaktivitas dengan JavaScript

Website portfolio kita saat ini masih **statis**. Di bab ini kita akan menambahkan **JavaScript** supaya:

1. Navbar otomatis berubah dari transparan → solid (dengan efek blur) saat di-scroll.
2. Tombol **Back to Top** muncul saat user scroll ke bawah.

File kita: `assets/script.js`.

### 3.1. Persiapan: Menghubungkan JS ke HTML

Di akhir `<body>` `index.html` (sebelum tag `</body>`), tambahkan:

```html
<!-- JS Bootstrap (wajib untuk komponen collapse, dropdown, dll) -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

<!-- JS kustom kita -->
<script src="assets/script.js"></script>
```

**Kenapa di akhir `<body>`?**
Supaya HTML selesai di-parse dulu, baru JS dijalankan. Kalau di `<head>`, JS bisa error karena elemen HTML belum ada.

### 3.2. Mengambil Elemen DOM

JavaScript butuh "pegangan" ke elemen HTML yang ingin dimanipulasi. Kita pakai `getElementById`:

```js
const navbar = document.getElementById("main-navbar");
const toTop = document.getElementById("to-top");
```

**Penjelasan:**

- `document.getElementById("main-navbar")` — Cari elemen HTML yang punya `id="main-navbar"` (yaitu `<nav>` kita).
- Hasilnya disimpan di variabel `navbar` (konstanta `const`).
- Sama untuk tombol `#to-top`.

### 3.3. Event Scroll

Kita mau JS bereaksi **setiap kali user scroll**. Pakai `window.onscroll`:

```js
window.onscroll = function () {
  if (window.pageYOffset > 50) {
    // Sudah scroll lebih dari 50px
    navbar.classList.add("navbar-fixed");
    navbar.classList.remove("bg-transparent");
    toTop.style.display = "flex";
  } else {
    // Masih di atas (scroll < 50px)
    navbar.classList.remove("navbar-fixed");
    navbar.classList.add("bg-transparent");
    toTop.style.display = "none";
  }
};
```

**Penjelasan baris per baris:**

| Baris                                       | Fungsi                                                           |
| ------------------------------------------- | ---------------------------------------------------------------- |
| `window.onscroll = function() { ... }`      | Pasang fungsi yang jalan setiap kali halaman di-scroll.          |
| `window.pageYOffset`                        | Posisi scroll vertikal (dalam pixel).                            |
| `if (... > 50)`                             | Kalau sudah scroll lebih dari 50px → user sudah "masuk" halaman. |
| `navbar.classList.add("navbar-fixed")`      | Tambah class CSS (efek glassmorphism dari Bab 2).                |
| `navbar.classList.remove("bg-transparent")` | Hapus class transparan.                                          |
| `toTop.style.display = "flex"`              | Tampilkan tombol to-top.                                         |
| `else { ... }`                              | Kalau user balik ke atas, kembalikan ke kondisi semula.          |

### 3.4. File `script.js` Lengkap

```js
const navbar = document.getElementById("main-navbar");
const toTop = document.getElementById("to-top");

window.onscroll = function () {
  if (window.pageYOffset > 50) {
    navbar.classList.add("navbar-fixed");
    navbar.classList.remove("bg-transparent");

    toTop.style.display = "flex";
  } else {
    navbar.classList.remove("navbar-fixed");
    navbar.classList.add("bg-transparent");

    toTop.style.display = "none";
  }
};
```

Simpel, kan? Hanya **16 baris** tapi efeknya besar! 🎉

### 3.5. Coba Tes Sendiri

1. Simpan semua file.
2. Buka `index.html` di browser.
3. **Scroll ke bawah** → lihat navbar berubah jadi putih + blur, tombol back-to-top muncul di kanan bawah.
4. **Scroll ke atas** → navbar transparan lagi, tombol hilang.

### 3.6. Konsep Penting yang Dipakai

| Konsep                      | Penjelasan                                   |
| --------------------------- | -------------------------------------------- |
| `document.getElementById()` | Mengambil elemen HTML berdasarkan `id`.      |
| `const`                     | Variabel konstan (nilai tidak berubah).      |
| `window.onscroll`           | Event yang terjadi saat user scroll halaman. |
| `classList.add()`           | Menambah class ke elemen.                    |
| `classList.remove()`        | Menghapus class dari elemen.                 |
| `style.display`             | Mengatur `display` CSS lewat JS.             |
| `if ... else`               | Percabangan logika.                          |

### Ringkasan Bab 3

Kamu sudah belajar:

- Menghubungkan file JS ke HTML.
- Mengambil elemen HTML dengan `getElementById`.
- Memakai event `onscroll`.
- Memanipulasi class CSS dengan `classList.add` / `classList.remove`.
- Memanipulasi style inline lewat JS.

Lanjut ke **Bab 4** untuk deploy website ke internet! 🌍

---

## Bab 4 — Kesimpulan & Cara Deploy Website ke Vercel

Selamat! 🎉 Website portfolio kamu sudah jadi dan berjalan di komputer lokal. Sekarang saatnya **meng-online-kan** supaya bisa diakses semua orang di internet. Kita akan deploy ke **Vercel** — platform gratis, cepat, dan mudah dipakai.

### 4.1. Apa yang Sudah Kita Pelajari?

Recap singkat perjalanan kita:

| Bab       | Materi                                                                                                 |
| --------- | ------------------------------------------------------------------------------------------------------ |
| **Bab 1** | Setup folder, struktur HTML dasar, Navbar Bootstrap, Hero section dengan grid system.                  |
| **Bab 2** | Custom CSS: font Inter, smooth scroll, glassmorphism navbar, warna pink `#be185d`, tombol back-to-top. |
| **Bab 3** | JavaScript: efek navbar berubah saat scroll, tombol back-to-top muncul/hilang.                         |

**File akhir yang kamu punya:**

- `index.html` — Halaman utama (~739 baris).
- `assets/style.css` — Styling kustom (~55 baris).
- `assets/script.js` — Interaktivitas (~16 baris).
- `img/` — Semua gambar (logo, foto, portfolio, klien).

Total: **cukup 3 file kode** untuk website portfolio yang cantik & interaktif! 🚀

### 4.2. Persiapan Deploy

Sebelum deploy, pastikan:

1. **Akun GitHub** — Daftar gratis di [github.com](https://github.com) kalau belum punya.
2. **Akun Vercel** — Nanti daftar pakai akun GitHub di [vercel.com](https://vercel.com).
3. **Git terinstall** — Download di [git-scm.com](https://git-scm.com/).
4. **Folder proyek** rapi seperti struktur di Bab 1.3.

### 4.3. Langkah 1: Upload Proyek ke GitHub

#### Cara A: Pakai Git (rekomendasi)

Buka terminal / PowerShell di folder proyek, lalu jalankan:

```bash
git init
git add .
git commit -m "Initial commit: portfolio website"
```

Lalu bikin **repository baru** di GitHub (https://github.com/new), beri nama, **jangan** centang "Add a README file", klik **Create repository**. GitHub akan menampilkan instruksi berikutnya, jalankan:

```bash
git remote add origin https://github.com/USERNAME/portfolio-bootstrap.git
git branch -M main
git push -u origin main
```

> Ganti `USERNAME` dengan username GitHub kamu.

#### Cara B: Upload Manual via Web

1. Buka https://github.com/new
2. Bikin repository baru (misal: `portfolio-bootstrap`).
3. **Jangan** centang "Add a README file".
4. Klik **uploading an existing file**.
5. Drag & drop semua file & folder proyek (`index.html`, `assets/`, `img/`).
6. Klik **Commit changes**.

### 4.4. Langkah 2: Hubungkan Vercel ke GitHub

1. Buka [vercel.com](https://vercel.com) dan klik **Sign Up**.
2. Pilih **Continue with GitHub**.
3. Authorize Vercel untuk akses GitHub kamu.
4. Setelah masuk ke dashboard, klik **Add New → Project**.

### 4.5. Langkah 3: Import Project

1. Pilih repository `portfolio-bootstrap` dari daftar repo GitHub kamu.
2. Klik **Import**.

### 4.6. Langkah 4: Konfigurasi (Paling Penting!)

Vercel biasanya sudah auto-detect kalau ini static site, jadi settingan default **sudah benar**. Tapi pastikan:

| Setting              | Isi                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------ |
| **Project Name**     | (opsional) nama subdomain, misal `portfolio-nama` → jadi `portfolio-nama.vercel.app` |
| **Framework Preset** | `Other` (karena kita tidak pakai framework, cuma HTML biasa)                         |
| **Root Directory**   | `./` (biarkan default)                                                               |
| **Build Command**    | _(kosongkan)_                                                                        |
| **Output Directory** | _(kosongkan)_                                                                        |

Karena website kita **100% statis** (HTML + CSS + JS biasa, tidak ada proses build), semua kolom build bisa **dikosongkan**.

### 4.7. Langkah 5: Klik Deploy!

1. Klik tombol **Deploy** 🚀
2. Tunggu 10–30 detik. Vercel akan build & deploy.
3. Kalau sukses, muncul confetti 🎉 dan URL website kamu, misal:
   ```
   https://portfolio-nama.vercel.app
   ```

### 4.8. Tes Website Online

1. Buka URL Vercel kamu di **HP** dan **laptop** lain.
2. Coba scroll, klik menu navbar, klik tombol back-to-top.
3. Website harusnya tetap jalan sempurna — **itu artinya berhasil!** ✅

### 4.9. Update Website Setelahnya?

Setiap kali kamu push perubahan ke GitHub:

```bash
git add .
git commit -m "Update konten portfolio"
git push
```

Vercel **otomatis** rebuild & deploy ulang. Kamu tidak perlu klik apa-apa lagi. Magic! ✨

### 4.10. (Bonus) Pakai Domain Sendiri

Kalau kamu punya domain sendiri (misal `namakamu.com`):

1. Beli domain di [Niagahoster](https://niagahoster.co.id), [Namecheap](https://namecheap.com), dll.
2. Di Vercel project → **Settings → Domains**.
3. Tambahkan domain kamu, ikuti instruksi DNS.
4. Tunggu propagasi (bisa 1–24 jam).

### Ringkasan Bab 4

Kamu sudah belajar:

- Recap seluruh materi (Bab 1–3).
- Upload proyek ke GitHub.
- Mendaftar & setup Vercel.
- Deploy static website ke Vercel.
- Workflow update otomatis (push → auto-deploy).
- (Bonus) Menghubungkan domain sendiri.

---

## Penutup

Selamat! 🎊 Kamu sudah berhasil membuat dan meng-online-kan website portfolio. Beberapa hal yang bisa kamu lakukan selanjutnya:

- **Personalisasi** — Ganti `Your Name`, foto, dan konten di `index.html`.
- **Tambah section** — Misal: Skills, Services, Testimonials.
- **Hubungkan form Contact** ke layanan seperti [Formspree](https://formspree.io) atau [Web3Forms](https://web3forms.com).
- **Tambah animasi** — Pakai [AOS](https://michalsnik.github.io/aos/) atau library animasi lain.
- **Pelajari framework** — Kalau sudah mahir, coba React, Vue, atau Svelte.

**Selamat berkarya & semangat belajar!** 💪✨

---

> Dibuat dengan ❤️ untuk peserta workshop web design.
