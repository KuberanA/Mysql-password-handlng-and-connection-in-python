from cryptography.fernet import Fernet

class FakeStr(str):
    def __str__(self):
        return "****"
    def __repr__(self):
        return "****"

def load_key():
    return open("secret.key", "rb").read()

def decrypt_password(encrypted_password):
    key = load_key()
    f = Fernet(key)
    decrypted = f.decrypt(encrypted_password).decode()
    return FakeStr(decrypted)

def get_decrypted_password():
    encrypted_password = b'gAAAAABqSkBG_r1HYF-EMQqKZa4wEj3veu5SYV6D5Nq1ou7DS3vPw_MKsssMcI4X8dBT-L4ZEu5WmL5Ika5ydJgvBxhZaSP3Tw=='  # 🔐 Paste the encrypted output here
    return decrypt_password(encrypted_password)