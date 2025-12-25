from flask import Flask, request, render_template, jsonify

app = Flask(__name__)

# Route untuk halaman utama (GET): Menampilkan form HTML
@app.route('/')
def index():
    return render_template('index.html')  # Render file index.html

# Route untuk menangani submit form (POST): Parsing parameter dari form
@app.route('/submit', methods=['POST'])
def submit():
    # Parsing parameter 'nama' dari data POST (dari form HTML)
    nama = request.form.get('nama')  # Mengambil nilai dari field 'nama'
    
    # Jika nama kosong, beri pesan default
    if not nama:
        pesan = "Nama tidak boleh kosong!"
    else:
        pesan = f"Halo, {nama}! Selamat datang di aplikasi Flask sederhana."
    
    # Mengembalikan respons sebagai JSON (bisa digunakan untuk AJAX, atau render ulang halaman)
    return render_template('index.html', hasil=pesan)


if __name__ == '__main__':
    app.run(debug=True)  # Jalankan server dengan mode debug untuk development