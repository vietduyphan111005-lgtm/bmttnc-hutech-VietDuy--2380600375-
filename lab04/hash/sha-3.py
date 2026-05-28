from Crypto.Hash import SHA3_256

def sha3(message):
    # Khởi tạo đối tượng SHA3_256
    sha3_hash = SHA3_256.new()
    # Cập nhật dữ liệu vào đối tượng hash
    sha3_hash.update(message)
    # Trả về mã băm dưới dạng byte
    return sha3_hash.digest()

def main():
    # Nhận dữ liệu từ người dùng và chuyển sang dạng bytes
    text = input("Nhập chuỗi văn bản: ").encode('utf-8')
    hashed_text = sha3(text)
    
    # In kết quả
    print("Chuỗi văn bản đã nhập:", text.decode('utf-8'))
    print("SHA-3 Hash:", hashed_text.hex())

if __name__ == "__main__":
    main()