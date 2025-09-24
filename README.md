# Instagram Scraper

Proyek untuk melakukan scraping data dari platform media sosial Instagram. Aplikasi ini menggunakan Selenium WebDriver untuk mengotomatisasi browser dan mengumpulkan data postingan berdasarkan hashtag tertentu.

## ✨ Fitur Utama

- 🔍 **Pencarian Hashtag**: Mencari postingan berdasarkan hashtag yang ditentukan
- 📊 **Ekstraksi Data**: Mengumpulkan data lengkap dari setiap postingan
- 🤖 **Otomatisasi Browser**: Menggunakan Selenium dengan Firefox WebDriver
- 🐳 **Docker Support**: Mendukung deployment menggunakan Docker
- 📁 **Output JSON**: Menyimpan hasil scraping dalam format JSON
- 🔒 **Environment Configuration**: Konfigurasi yang aman menggunakan environment variables

## 📋 Data yang Dikumpulkan

Setiap postingan yang berhasil di-scrape akan menghasilkan data berikut:

- **URL Postingan**: Link langsung ke postingan Instagram
- **Username**: Nama pengguna yang memposting
- **Caption**: Teks lengkap dari postingan
- **Timestamp**: Waktu posting dalam format ISO
- **Relative Time**: Waktu relatif (contoh: "3w", "2d")
- **Hashtags**: Daftar hashtag yang digunakan dalam postingan

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Firefox browser (untuk mode non-headless)
- Docker (opsional, untuk containerized deployment)

### 1. Clone Repository

```bash
git clone <repository-url>
cd instagram-scrapper
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Konfigurasi Environment Variables

Buat file `.env` di root directory:

```env
INSTAGRAM_USERNAME=your_instagram_username
INSTAGRAM_PASSWORD=your_instagram_password
HEADLESS=True
```

### 4. Jalankan Scraper

```bash
python scrape_demo.py
```

## 🐳 Menggunakan Docker

### Build dan Run dengan Docker Compose

```bash
docker-compose up --build
```

### Build dan Run Manual dengan Docker

```bash
# Build image
docker build -t instagram-scraper .

# Run container
docker run --env-file .env -v $(pwd)/data:/app/data instagram-scraper
```

## 📁 Struktur Project

```
instagram-scrapper/
├── config.py              # Konfigurasi aplikasi
├── utils.py               # Utility functions (WebDriver setup, sleep functions)
├── scrape_demo.py         # Main scraper script
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
├── .env                   # Environment variables (buat file ini)
├── data/                  # Folder untuk menyimpan hasil scraping
│   └── results_demo.json  # Contoh hasil scraping
└── README.md              # Dokumentasi project
```

## ⚙️ Konfigurasi

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `INSTAGRAM_USERNAME` | Username Instagram | - | ✅ Ya |
| `INSTAGRAM_PASSWORD` | Password Instagram | - | ✅ Ya |
| `HEADLESS` | Mode browser (True/False) | `True` | ❌ Tidak |

### Parameter Script

Anda dapat memodifikasi parameter di `scrape_demo.py`:

```python
# Ubah hashtag yang ingin di-scrape
keyword = "Demo"  # Ganti dengan hashtag yang diinginkan

# Ubah jumlah scroll untuk mengumpulkan lebih banyak link
links = collect_post_links(driver, scrolls=4)  # Default: 3

# Ubah jumlah postingan yang akan di-scrape
for l in links[:5]:  # Ganti angka untuk scrape lebih banyak
```

## 📊 Contoh Output

Hasil scraping disimpan dalam format JSON:

```json
[
  {
    "url": "https://www.instagram.com/p/DN8sCLDkmxX/",
    "username": "ctd.insider",
    "caption": "Gedung DPRD Makassar dan Gedung DPRD Sulsel di Jalan Urip Sumohardjo, Kota Makassar ludes terbakar...",
    "datetime": "2025-08-29T18:03:12.000Z",
    "posted": "3w",
    "hashtags": [
      "#ctdinsider",
      "#demo",
      "#dpr",
      "#dprd",
      "#polisi",
      "#makassar",
      "#sulawesiselatan"
    ]
  }
]
```

## 🔧 Dependencies

- **selenium**: Web automation framework
- **webdriver-manager**: Automatic WebDriver management
- **python-dotenv**: Environment variable management
- **geckodriver-autoinstaller**: Automatic GeckoDriver installation

## ⚠️ Disclaimer

**PENTING**: Penggunaan scraper ini harus mematuhi:

1. **Terms of Service Instagram**: Pastikan penggunaan sesuai dengan ketentuan Instagram
2. **Rate Limiting**: Aplikasi sudah memiliki random sleep untuk menghindari rate limiting
3. **Legal Usage**: Gunakan hanya untuk tujuan penelitian atau analisis data publik
4. **Ethical Considerations**: Hormati privasi pengguna dan batasi penggunaan data

## 🛠️ Troubleshooting

### Error: "Gagal login atau butuh verifikasi"

- Pastikan username dan password benar
- Instagram mungkin memerlukan verifikasi 2FA
- Coba gunakan mode non-headless: set `HEADLESS=False` di `.env`

### Error: "Gagal menemukan konten hashtag"

- Instagram mungkin mengubah layout halaman
- Coba kurangi jumlah scroll atau tambah delay
- Pastikan koneksi internet stabil

### Error: "WebDriver tidak ditemukan"

- Pastikan Firefox terinstall (untuk mode non-headless)
- Dependencies akan otomatis terinstall via `geckodriver-autoinstaller`

## 🤝 Contributing

1. Fork repository
2. Buat feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

## 📞 Contact

Project Link: [https://github.com/AlGhani26/instagram-scrapper](https://github.com/AlGhani26/instagram-scrapper)

---

**Catatan**: Pastikan untuk menggunakan aplikasi ini secara bertanggung jawab dan sesuai dengan hukum yang berlaku di negara Anda.
