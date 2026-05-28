import hashlib

def calculate_md5(input_string):
    # Khởi tạo đối tượng MD5
    md5_hash = hashlib.md5()
    # Cập nhật dữ liệu vào đối tượng (phải chuyển chuỗi sang bytes)
    md5_hash.update(input_string.encode('utf-8'))
    # Trả về kết quả dưới dạng chuỗi hexa
    return md5_hash.hexdigest()

# Nhận dữ liệu từ người dùng
input_string = input("Nhập chuỗi cần băm: ")
md5_hash = calculate_md5(input_string)

# In kết quả
print("Mã băm MD5 của chuỗi '{}' là: {}".format(input_string, md5_hash))