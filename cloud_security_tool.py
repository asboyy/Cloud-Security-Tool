from cryptography.fernet import Fernet
import os

# -----------------------------
# Setup Keamanan Cloud
# -----------------------------
def setup_keamanan():
    if not os.path.exists("cloud_secret.key"):
        key = Fernet.generate_key()
        with open("cloud_secret.key", "wb") as file:
            file.write(key)

def muat_kunci():
    return open("cloud_secret.key", "rb").read()

def enkripsi_password(password):
    f = Fernet(muat_kunci())
    return f.encrypt(password.encode())

def dekripsi_password(password_terenkripsi):
    f = Fernet(muat_kunci())
    return f.decrypt(password_terenkripsi).decode()

# -----------------------------
# EKSEKUSI KASUS 1
# -----------------------------
setup_keamanan()

print("=== REGISTRASI AKUN ===")
username = input("Masukkan username: ")
password = input("Masukkan password: ")

password_terenkripsi = enkripsi_password(password)

print("\n[DATA YANG DISIMPAN DI CLOUD]")
print("Username :", username)
print("Password :", password_terenkripsi.decode())

print("\n=== LOGIN AKUN ===")
password_login = input("Masukkan password: ")

password_asli = dekripsi_password(password_terenkripsi)

if password_login == password_asli:
    print("Login berhasil ✅")
else:
    print("Login gagal ❌")
