# Starter Kit Praktikum 09: SQLite Simpel dengan Flask-SQLAlchemy ORM

Repositori **Starter Kit Praktikum 09 Pemrograman Web** berisi tampilan HTML & CSS Kantin Kampus (`base.html`, `index.html`, `edit.html`, `style.css`) yang sudah jadi sehingga kita bisa fokus penuh **mengisi kode SQLite ORM di `app.py` berurutan dari atas ke bawah (Langkah 1 sampai Langkah 7)**.

---

## Panduan Cepat Memulai (Langkah 00)

### 1. Clone Repositori & Masuk Folder
```bash
git clone https://github.com/Faiz-abdurrachman/pertemuan_09_pemweb.git praktikum-p09
cd praktikum-p09
code .
```

### 2. Buat & Aktifkan Virtual Environment
```bash
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (CMD)
.venv\Scripts\activate.bat

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependensi (Hanya 2 Paket!)
```bash
pip install -r requirements.txt
```

### 4. Lengkapi `app.py` Berurutan dari Atas ke Bawah
Coba langsung `python app.py` — tampilan halaman `http://127.0.0.1:5000/` sudah langsung aktif dengan tabel kosong (`Total: 0 Menu`). Setelah itu, ikuti slot komentar di `app.py`:
1. **Langkah 1**: Koneksi SQLite (`'sqlite:///kantin.db'` dan `db = SQLAlchemy(app)`).
2. **Langkah 2**: Buat class `Menu(db.Model)` (`id`, `nama`, `harga`, `kategori`).
3. **Langkah 3**: Buat database & tabel otomatis (`with app.app_context(): db.create_all()`).
4. **Langkah 4**: Ganti stub `def index():` dengan query READ, `.contains(cari)`, `.order_by(...)`, dan `Menu.query.count()`.
5. **Langkah 5**: Tempel route `POST /tambah` (`db.session.add(...)` + `commit()`).
6. **Langkah 6**: Tempel route `GET/POST /edit/<int:id>` (`db.get_or_404(Menu, id)` + `commit()`).
7. **Langkah 7**: Tempel route `POST /hapus/<int:id>` (`db.session.delete(...)` + `commit()`).
