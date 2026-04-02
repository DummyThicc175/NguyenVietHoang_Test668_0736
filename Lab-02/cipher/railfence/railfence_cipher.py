class RailFenceCipher:
    def __init__(self):
        pass

    def rail_fence_encrypt(self, plain_text, num_rails):
        # Tạo các hàng (rails) trống
        rails = [[] for _ in range(num_rails)]
        rail_index = 0
        direction = 1  # 1: xuống, -1: lên

        for char in plain_text:
            rails[rail_index].append(char)
            
            # Đổi hướng khi chạm đỉnh hoặc đáy
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            
            rail_index += direction

        # Nối các ký tự trong từng hàng lại để tạo thành cipher text
        cipher_text = ''.join(''.join(rail) for rail in rails)
        return cipher_text

    def rail_fence_decrypt(self, cipher_text, num_rails):
        # Bước 1: Xác định số lượng ký tự trong mỗi hàng
        rail_lengths = [0] * num_rails
        rail_index = 0
        direction = 1

        for _ in range(len(cipher_text)):
            rail_lengths[rail_index] += 1
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            rail_index += direction

        # Bước 2: Chia cipher_text vào các hàng dựa trên độ dài đã tính
        rails = []
        start = 0
        for length in rail_lengths:
            rails.append(cipher_text[start : start + length])
            start += length

        # Bước 3: Đọc các ký tự theo hình zigzag để giải mã
        plain_text = ""
        rail_index = 0
        direction = 1

        # Chuyển đổi chuỗi trong rails thành list để có thể pop hoặc dùng index
        rails = [list(rail) for rail in rails]

        for _ in range(len(cipher_text)):
            plain_text += rails[rail_index][0]
            rails[rail_index] = rails[rail_index][1:] # Xóa ký tự đã dùng
            
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            rail_index += direction

        return plain_text

