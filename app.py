from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'kunci_rahasia_anda'

# Rute Halaman Login
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        password = request.form.get('password')
        
        # Validasi password kelas
        if password == '190411':
            session['user'] = 'authenticated'
            return redirect(url_for('beranda'))
        else:
            return render_template('login.html', error="Password salah!")
            
    return render_template('login.html')

# Rute Halaman Beranda (DIPROTEKSI)
@app.route('/beranda')
def beranda():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

# Rute Halaman Struktur & Piket (DIPROTEKSI)
@app.route('/struktur-kelas')
def struktur_kelas():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('struktur.html')

# Rute Halaman Utama Galeri (DIPROTEKSI)
@app.route('/galeri')
def galeri():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('galeri.html')

# Rute Dinamis untuk Folder Galeri (DIPROTEKSI)
@app.route('/galeri/<nama_folder>')
def detail_galeri(nama_folder):
    if 'user' not in session:
        return redirect(url_for('login'))
        
    # Pengaturan daftar foto di dalam masing-masing folder
    if nama_folder == 'sekelas':
        judul = "Foto Sekelas"
        foto_list = ['sekelas1.jpg.jpeg', 'sekelas2.jpg.jpeg', 'sekelas3.jpg.jpeg'] 
    elif nama_folder == 'agustusan':
        judul = "Keseruan Agustusan"
        foto_list = ['agustusan1.jpg.jpeg', 'agustusan2.jpg.jpeg']
    elif nama_folder == 'random':
        judul = "Foto Random"
        foto_list = ['random1.jpg.jpeg', 'random2.jpg.jpeg', 'random3.jpg.jpeg', 'random4.jpg.jpeg', 'random5.jpg.jpeg']
    else:
        return "Folder tidak ditemukan", 404

    return render_template('folder_galeri.html', nama_folder=judul, daftar_foto=foto_list)

# Rute Logout (Menghapus sesi agar harus login lagi)
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)