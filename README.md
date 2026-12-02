# 🛒 AutomationExercise Web UI Automation Testing

Proyek automation testing berbasis web untuk menguji fungsionalitas pada website **AutomationExercise** (seperti alur login, logout, dan pencarian produk). Pengujian ini dibangun menggunakan **Python**, **Pytest**, **Playwright** untuk automasi browser, pola desain **Page Object Model (POM)** dengan pemisahan locator, fixtures, dan data uji, serta **Allure Report** untuk pelaporan hasil pengujian secara visual dan interaktif.

---

## 🛠️ Tech Stack & Tools

- **Bahasa Pemrograman:** Python 3.x
- **Testing Framework:** Pytest (`pytest`, `pytest-playwright`)
- **Web Automation Tool:** Playwright (`playwright`)
- **Design Pattern:** Page Object Model (POM)
- **Reporting:** Allure Report (`allure-pytest`)

---

## 📋 Prasyarat (Prerequisites)

Sebelum menjalankan proyek ini di lokal, pastikan perangkat Anda sudah terinstal:

- **Python** (versi 3.8 atau lebih baru)
- **Allure Commandline** (diperlukan untuk men-generate dan melihat laporan Allure)
- **Git**

---

## 🚀 Instalasi & Konfigurasi

Ikuti langkah-langkah berikut untuk menyiapkan environment pengujian di komputer lokal Anda:

### 1. Clone Repositori

```bash
git clone https://github.com/fadilsastromidjojo/Automation-Testing-Website-AutomationExercise.git
cd Automation-Testing-Website-AutomationExercise
```

### 2. Membuat & Mengaktifkan Virtual Environment

Disarankan menggunakan virtual environment agar dependensi proyek terisolasi dengan baik.

- **Membuat virtual environment:**

  ```bash
  python -m venv env
  ```

- **Mengaktifkan virtual environment:**
  - **Windows:**
    ```bash
    env\Scripts\activate
    ```
  - **macOS / Linux:**
    ```bash
    source env/bin/activate
    ```

### 3. Install Dependensi & Browser Playwright

Instal seluruh library dari `requirements.txt`, lalu instal binary browser yang dibutuhkan oleh Playwright:

```bash
pip install -r requirements.txt
playwright install
```

---

## ▶️ Menjalankan Pengujian (Running Tests)

Pastikan virtual environment dalam keadaan aktif sebelum menjalankan perintah berikut:

- **Menjalankan seluruh test case sekaligus:**

  ```bash
  pytest
  ```

- **Menjalankan satu file test spesifik (contoh):**

  ```bash
  pytest tests/test_login.py
  ```

- **Menjalankan seluruh test sekaligus dengan menyimpan hasil Allure:**
  ```bash
  pytest --alluredir=allure-results
  ```

---

## 📊 Melihat Laporan Pengujian (Allure Report)

Setelah menjalankan pengujian dengan flag `--alluredir=allure-results`, jalankan perintah berikut untuk membuka laporan visual di browser:

```bash
allure serve allure-results
```

---

## 🛑 Menonaktifkan Virtual Environment

Setelah selesai menjalankan pengujian, Anda dapat keluar dari virtual environment dengan perintah:

```bash
deactivate
```

---

## 📁 Struktur Proyek

```text
Automation-Testing-Website-AutomationExercise/
├── data/                   # Data pengujian (test data)
├── fixtures/               # Konfigurasi / fixture pengujian (misalnya pengaturan browser & headless mode)
├── locators/               # Penyimpanan selector / locator elemen halaman web
├── pages/                  # Class Page Object Model (aksi & interaksi per halaman)
├── tests/                  # Kumpulan file skenario pengujian UI
├── utils/                  # Fungsi utilitas / helper pendukung pengujian
├── .gitignore              # Daftar file dan folder yang diabaikan oleh Git
├── conftest.py             # Konfigurasi global Pytest dan shared fixtures
├── requirements.txt        # Daftar dependensi library Python
└── README.md               # Dokumentasi proyek
```
