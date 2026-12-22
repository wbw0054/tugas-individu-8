import os
from functools import wraps
from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, flash, session, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from forms import KontakForm, ProdukForm, LoginForm

# Load environment variables dari file .env
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'fallback-secret-key')
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'fallback-jwt-secret')

jwt = JWTManager(app)

# Akun uji dengan password ter-hash (jangan simpan plaintext)
users = {
    "admin": {
        "password": generate_password_hash("admin123"),
        "role": "admin",
        "nama": "Administrator"
    },
    "budi": {
        "password": generate_password_hash("budi123"),
        "role": "pelanggan",
        "nama": "Budi Pelanggan"
    }
}

# Data produk & pesan
produk_list = [
    {"id": 1, "nama": "Buku", "harga": 5000, "stok": 10},
    {"id": 2, "nama": "Pensil", "harga": 2000, "stok": 0},
    {"id": 3, "nama": "Penggaris", "harga": 3000, "stok": 15},
    {"id": 4, "nama": "Penghapus", "harga": 1000, "stok": 5},
    {"id": 5, "nama": "Buku Gambar", "harga": 8000, "stok": 2},
]
pesan_list = []

# ==========================================
# DECORATOR OTENTIKASI & OTORISASI
# ==========================================
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash('Silakan login terlebih dahulu.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if session.get('role') != role:
                flash('Akses ditolak! Anda tidak memiliki izin untuk halaman ini.', 'danger')
                return redirect(url_for('home'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# ==========================================
# ROUTE HALAMAN WEB (SESSION)
# ==========================================
@app.route('/')
def home():
    return render_template('index.html', active_page='home', produk=produk_list)

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = users.get(form.username.data)
        if user and check_password_hash(user['password'], form.password.data):
            session['username'] = form.username.data
            session['role'] = user['role']
            session['nama'] = user['nama']
            flash(f"Berhasil login sebagai {user['nama']} ({user['role']}).", 'success')
            if user['role'] == 'admin':
                return redirect(url_for('admin_dashboard'))
            return redirect(url_for('home'))
        flash('Username atau password salah.', 'danger')
    return render_template('login.html', active_page='login', form=form)

@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah logout.', 'info')
    return redirect(url_for('login'))

@app.route('/kontak', methods=['GET', 'POST'])
@login_required
@role_required('pelanggan')
def kontak():
    form = KontakForm()
    if form.validate_on_submit():
        pesan_list.append({
            "nama": form.nama.data,
            "email": form.email.data,
            "pesan": form.pesan.data
        })
        flash('Pesan/pesanan Anda berhasil dikirim! Terima kasih.', 'success')
        return redirect(url_for('kontak'))
    return render_template('kontak.html', active_page='kontak', form=form)

@app.route('/admin', methods=['GET', 'POST'])
@login_required
@role_required('admin')
def admin_dashboard():
    form = ProdukForm()
    if form.validate_on_submit():
        id_baru = max([p['id'] for p in produk_list], default=0) + 1
        produk_list.append({
            "id": id_baru,
            "nama": form.nama.data,
            "harga": form.harga.data,
            "stok": form.stok.data
        })
        flash(f'Produk "{form.nama.data}" berhasil ditambahkan!', 'success')
        return redirect(url_for('admin_dashboard'))

    total_produk = len(produk_list)
    total_stok = sum(p['stok'] for p in produk_list)
    produk_habis = sum(1 for p in produk_list if p['stok'] == 0)

    return render_template(
        'admin.html',
        active_page='admin',
        produk=produk_list,
        form=form,
        pesan_list=pesan_list,
        total_produk=total_produk,
        total_stok=total_stok,
        produk_habis=produk_habis
    )

# ==========================================
# ENDPOINT API DENGAN JWT
# ==========================================
@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    password = data.get('password')

    user = users.get(username)
    if not user or not check_password_hash(user['password'], password or ''):
        return jsonify({"msg": "Username atau password salah"}), 401

    access_token = create_access_token(
        identity=username,
        additional_claims={"role": user['role']}
    )
    return jsonify(access_token=access_token), 200

@app.route('/api/produk', methods=['GET'])
@jwt_required()
def api_produk():
    current_user = get_jwt_identity()
    return jsonify({
        "user": current_user,
        "produk": produk_list
    }), 200

if __name__ == '__main__':
    app.run(debug=True)