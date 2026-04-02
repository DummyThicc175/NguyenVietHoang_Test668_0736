from flask import Flask, render_template, request
# Giả sử cấu trúc folder của bạn là cipher/caesar.py
from cipher.caesar import CaesarCipher
from cipher.playfair import PlayFairCipher
from cipher.railfence import RailFenceCipher
from cipher.transposition import TranspositionCipher
from cipher.vigenere import VigenereCipher
app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/caesar")
def caesar():
    return render_template('caesar.html')

@app.route("/encrypt", methods=['POST'])
def caesar_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    
    # Khởi tạo class và xử lý
    caesar_tool = CaesarCipher()
    encrypted_text = caesar_tool.encrypt_text(text, key)
    
    # Trả về template caesar.html cùng với kết quả mã hóa
    return render_template('caesar.html', 
                           encrypted_text=encrypted_text, 
                           original_text=text, 
                           key_plain=key)

@app.route("/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    
    caesar_tool = CaesarCipher()
    decrypted_text = caesar_tool.decrypt_text(text, key)
    
    # Trả về template caesar.html cùng với kết quả giải mã
    return render_template('caesar.html', 
                           decrypted_text=decrypted_text, 
                           cipher_text=text, 
                           key_cipher=key)


pf_tool = PlayFairCipher()
@app.route("/playfair")
def playfair():
    return render_template('playfair.html')

@app.route("/playfair_encrypt", methods=['POST'])
def playfair_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKeyPlain']
    
    # 1. Tạo ma trận từ key
    matrix = pf_tool.create_playfair_matrix(key)
    # 2. Mã hóa
    result = pf_tool.playfair_encrypt(text, matrix)
    
    return render_template('playfair.html', 
                           encrypted_text=result, 
                           original_text=text, 
                           key_plain=key)

@app.route("/playfair_decrypt", methods=['POST'])
def playfair_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKeyCipher']
    
    # 1. Tạo ma trận từ key
    matrix = pf_tool.create_playfair_matrix(key)
    # 2. Giải mã
    result = pf_tool.playfair_decrypt(text, matrix)
    
    return render_template('playfair.html', 
                           decrypted_text=result, 
                           cipher_text=text, 
                           key_cipher=key)





rf_tool = RailFenceCipher()

@app.route("/railfence")
def railfence():
    return render_template('railfence.html')

@app.route("/railfence_encrypt", methods=['POST'])
def rf_encrypt():
    text = request.form['inputPlainText']
    # RailFence yêu cầu Key là số nguyên (số hàng)
    try:
        rails = int(request.form['inputRailsPlain'])
    except ValueError:
        rails = 2 # Mặc định nếu nhập lỗi
    
    result = rf_tool.rail_fence_encrypt(text, rails)
    
    return render_template('railfence.html', 
                           encrypted_text=result, 
                           original_text=text, 
                           key_plain=rails)

@app.route("/railfence_decrypt", methods=['POST'])
def rf_decrypt():
    text = request.form['inputCipherText']
    try:
        rails = int(request.form['inputRailsCipher'])
    except ValueError:
        rails = 2
    
    result = rf_tool.rail_fence_decrypt(text, rails)
    
    return render_template('railfence.html', 
                           decrypted_text=result, 
                           cipher_text=text, 
                           key_cipher=rails)





trans_tool = TranspositionCipher()

@app.route("/transposition")
def transposition():
    return render_template('transposition.html')

@app.route("/trans_encrypt", methods=['POST'])
def trans_encrypt():
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain']) # Key hoán vị thường là số cột (int)
    
    # Gọi hàm encrypt từ class của bạn
    result = trans_tool.encrypt(text, key)
    
    return render_template('transposition.html', 
                           encrypted_text=result, 
                           original_text=text, 
                           key_plain=key)

@app.route("/trans_decrypt", methods=['POST'])
def trans_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    
    # Gọi hàm decrypt từ class của bạn
    result = trans_tool.decrypt(text, key)
    
    return render_template('transposition.html', 
                           decrypted_text=result, 
                           cipher_text=text, 
                           key_cipher=key)





vigenere_tool = VigenereCipher()

@app.route("/vigenere")
def vigenere():
    return render_template('vigenere.html')

@app.route("/vigenere_encrypt", methods=['POST'])
def vi_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKeyPlain']
    
    # Thực hiện mã hóa
    result = vigenere_tool.vigenere_encrypt(text, key)
    
    return render_template('vigenere.html', 
                           encrypted_text=result, 
                           original_text=text, 
                           key_plain=key)

@app.route("/vigenere_decrypt", methods=['POST'])
def vi_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKeyCipher']
    
    # Thực hiện giải mã
    result = vigenere_tool.vigenere_decrypt(text, key)
    
    return render_template('vigenere.html', 
                           decrypted_text=result, 
                           cipher_text=text, 
                           key_cipher=key)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)