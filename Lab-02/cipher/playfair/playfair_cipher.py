class PlayFairCipher:
    def __init__(self):
        pass

    def create_playfair_matrix(self, key):
        # Chuẩn hóa key: viết hoa, đổi J thành I
        key = key.upper().replace("J", "I")
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        seen = set()
        matrix = []

        # Thêm các ký tự từ key vào matrix trước
        for char in key:
            if char.isalpha() and char not in seen:
                seen.add(char)
                matrix.append(char)

        # Thêm các ký tự còn lại của bảng chữ cái
        for char in alphabet:
            if char not in seen:
                seen.add(char)
                matrix.append(char)

        # Chia mảng thành ma trận 5x5
        playfair_matrix = [matrix[i:i+5] for i in range(0, 25, 5)]
        return playfair_matrix

    def preprocess_text(self, text):
        # Viết hoa, đổi J thành I và chỉ giữ lại chữ cái
        text = text.upper().replace("J", "I")
        text = "".join(filter(str.isalpha, text))

        pairs = []
        i = 0
        while i < len(text):
            a = text[i]
            if i + 1 < len(text):
                b = text[i + 1]
                if a == b:
                    pairs.append(a + "X")
                    i += 1
                else:
                    pairs.append(a + b)
                    i += 2
            else:
                pairs.append(a + "X")
                i += 1
        return pairs

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        return None

    def playfair_encrypt(self, plain_text, matrix):
        pairs = self.preprocess_text(plain_text)
        encrypted_text = ""

        for pair in pairs:
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2: # Cùng hàng: dịch phải
                encrypted_text += matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
            elif col1 == col2: # Cùng cột: dịch xuống
                encrypted_text += matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
            else: # Khác hàng, khác cột: tạo hình chữ nhật
                encrypted_text += matrix[row1][col2] + matrix[row2][col1]
        
        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix):
        # Với decrypt, ta xử lý chuỗi thành các cặp 2 ký tự
        pairs = [cipher_text[i:i+2] for i in range(0, len(cipher_text), 2)]
        decrypted_text = ""

        for pair in pairs:
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2: # Cùng hàng: dịch trái
                decrypted_text += matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1) % 5]
            elif col1 == col2: # Cùng cột: dịch lên
                decrypted_text += matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
            else: # Hình chữ nhật
                decrypted_text += matrix[row1][col2] + matrix[row2][col1]

        # Hậu xử lý để loại bỏ ký tự 'X' độn (banro)
        banro = ""
        # Duyệt qua chuỗi đã giải mã để xử lý các ký tự 'X' kẹp giữa hoặc cuối
        for i in range(0, len(decrypted_text) - 2, 2):
            if decrypted_text[i] == decrypted_text[i+2] and decrypted_text[i+1] == "X":
                banro += decrypted_text[i]
            else:
                banro += decrypted_text[i] + decrypted_text[i+1]
        
        # Xử lý cặp ký tự cuối cùng
        last_pair = decrypted_text[-2:]
        if last_pair[1] == "X":
            banro += last_pair[0]
        else:
            banro += last_pair
            
        return banro