# =====================================================================
# STARTER KIT PRAKTIKUM 09: DATABASE SQLITE DENGAN FLASK-SQLALCHEMY
# =====================================================================
# Tampilan HTML & CSS sudah lengkap di folder templates/ dan static/.
# Ikuti [LANGKAH 1] sampai [LANGKAH 7] berurutan dari ATAS ke BAWAH!

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = 'kunci-rahasia-kantin'

# ---------------------------------------------------------------------
# [LANGKAH 1] KONEKSI DATABASE SQLITE
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kantin.db'
db = SQLAlchemy(app)
# Fungsi : Mengatur file database lokal (instance/kantin.db) & ORM db
# Aksi   : Tempel (paste) kode Langkah 1 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 2] MODEL TABEL MENU (1 Class = 1 Tabel di SQLite)
# Fungsi : Menentukan kolom id, nama, harga, kategori pada tabel Menu
# Aksi   : Tempel (paste) kode Langkah 2 tepat di bawah garis ini:
# ---------------------------------------------------------------------
class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    kategori = db.Column(db.String(50), default='Makanan')                                                                                                                                                               


# ---------------------------------------------------------------------
# [LANGKAH 3] BUAT FILE DATABASE & TABEL OTOMATIS
with app.app_context():
    db.create_all()
# Fungsi : Menciptakan file instance/kantin.db dan tabel dari Model
# Aksi   : Tempel (paste) kode Langkah 3 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 4] READ + SEARCH + URUTKAN + HITUNG TOTAL
# Fungsi : Mengambil semua menu dari SQLite untuk ditampilkan di HTML
# Aksi   : HAPUS 3 baris stub "@app.route('/')" di bawah ini, lalu GANTI
#          dengan kode Langkah 4! (Jangan sampai ada dua def index)
# ---------------------------------------------------------------------

@app.route('/')
def index():
    cari = request.args.get('cari', '')
    urut = request.args.get('urut', 'baru')

    q = Menu.query.filter(Menu.nama.contains(cari))
    menu_list = q.order_by(Menu.harga.asc() if urut == 'murah' else Menu.id.desc()).all()
    return render_template('index.html', menu_list=menu_list, total=Menu.query.count(), cari=cari, urut=urut)


# ---------------------------------------------------------------------
# [LANGKAH 5] CREATE (TAMBAH MENU BARU)
# Fungsi : Menerima data form POST /tambah lalu menyimpan ke SQLite
# Aksi   : Tempel (paste) kode Langkah 5 tepat di bawah garis ini:
# ---------------------------------------------------------------------
@app.route('/tambah', methods=['POST'])
def tambah():
    baru = Menu(
        nama=request.form['nama'],
        harga=int(request.form['harga']),
        kategori=request.form['kategori']
    )
    db.session.add(baru)
    db.session.commit()
    flash('Menu berhasil disimpan ke SQLite!', 'success')
    return redirect(url_for('index'))

# ---------------------------------------------------------------------
# [LANGKAH 6] UPDATE (EDIT MENU)
# Fungsi : Menampilkan form edit.html (GET) & menyimpan perubahan (POST)
# Aksi   : Tempel (paste) kode Langkah 6 tepat di bawah garis ini:
# ---------------------------------------------------------------------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    menu = db.get_or_404(Menu, id)
    if request.method == 'POST':
        menu.nama = request.form['nama']
        menu.harga = int(request.form['harga'])
        menu.kategori = request.form['kategori']
        db.session.commit()
        flash('Menu berhasil diperbarui!', 'success')
        return redirect(url_for('index'))
    return render_template('edit.html', menu=menu)

# ---------------------------------------------------------------------
# [LANGKAH 7] DELETE (HAPUS MENU)
# Fungsi : Menghapus 1 menu berdasarkan ID lewat POST /hapus/<id>
# Aksi   : Tempel (paste) kode Langkah 7 tepat di bawah garis ini:
# ---------------------------------------------------------------------
@app.route('/hapus/<int:id>', methods=['POST'])
def hapus(id):
    menu = db.get_or_404(Menu, id)
    db.session.delete(menu)
    db.session.commit()
    flash('Menu berhasil dihapus!', 'info')
    return redirect(url_for('index'))

# Bagian di bawah ini sudah siap — TIDAK PERLU DIUBAH
if __name__ == '__main__':
    app.run(debug=True, port=5000)
