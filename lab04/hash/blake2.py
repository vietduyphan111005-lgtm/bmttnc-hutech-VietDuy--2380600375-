import hashlib

def blake2(message):
    # Khởi tạo đối tượng BLAKE2b với kích thước mã băm là 64 bytes (512-bit)
    blake2_hash = hashlib.blake2b(digest_size=64)
    # Cập nhật dữ liệu vào đối tượng hash
    blake2_hash.update(message)
    # Trả về mã băm dưới dạng byte
    return blake2_hash.digest()

def main():
    # Nhận dữ liệu từ người dùng và chuyển sang dạng bytes
    text = input("Nhập chuỗi văn bản: ").encode('utf-8')
    hashed_text = blake2(text)
    
    # In kết quả
    print("Chuỗi văn bản đã nhập:", text.decode('utf-8'))
    print("BLAKE2 Hash:", hashed_text.hex())

if __name__ == "__main__":
    main()