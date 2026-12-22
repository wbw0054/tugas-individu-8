from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Email, NumberRange

# 1. Form Publik (Kontak / Pemesanan)
class KontakForm(FlaskForm):
    nama = StringField('Nama Lengkap', validators=[
        DataRequired(message='Nama wajib diisi.'),
        Length(min=3, max=50, message='Nama harus antara 3 hingga 50 karakter.')
    ])
    email = StringField('Email', validators=[
        DataRequired(message='Email wajib diisi.'),
        Email(message='Format email tidak valid.')
    ])
    pesan = TextAreaField('Pesan / Pesanan', validators=[
        DataRequired(message='Pesan wajib diisi.'),
        Length(min=10, max=300, message='Pesan minimal 10 karakter.')
    ])
    submit = SubmitField('Kirim Pesan')


# 2. Form Admin (Tambah Produk)
class ProdukForm(FlaskForm):
    nama = StringField('Nama Produk', validators=[
        DataRequired(message='Nama produk wajib diisi.'),
        Length(min=2, max=50, message='Nama produk minimal 2 karakter.')
    ])
    harga = IntegerField('Harga (Rp)', validators=[
        DataRequired(message='Harga wajib diisi.'),
        NumberRange(min=100, max=100000000, message='Harga minimal Rp 100.')
    ])
    stok = IntegerField('Stok', validators=[
        DataRequired(message='Stok wajib diisi.'),
        NumberRange(min=0, max=10000, message='Stok tidak boleh negatif.')
    ])
    submit = SubmitField('Simpan Produk')
    
    from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, Email, NumberRange

# ... (KontakForm dan ProdukForm yang sudah ada tetap biarkan) ...

# 3. Form Login
class LoginForm(FlaskForm):
    username = StringField('Username', validators=[
        DataRequired(message='Username wajib diisi.')
    ])
    password = PasswordField('Password', validators=[
        DataRequired(message='Password wajib diisi.')
    ])
    submit = SubmitField('Login')