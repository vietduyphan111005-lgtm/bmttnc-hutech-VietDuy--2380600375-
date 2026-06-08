import sys
from PIL import Image

def decode_image(encoded_image_path):
    # Mở ảnh đã được mã hóa
    img = Image.open(encoded_image_path)
    width, height = img.size
    binary_message = ""
    
    # Duyệt qua từng pixel để lấy bit thấp nhất (LSB)
    for row in range(height):
        for col in range(width):
            pixel = list(img.getpixel((col, row)))
            
            for color_channel in range(3):
                # Lấy bit cuối cùng của mỗi kênh màu
                binary_message += format(pixel[color_channel], '08b')[-1]
    
    # Chuyển đổi chuỗi nhị phân ngược lại thành văn bản
    message = ""
    for i in range(0, len(binary_message), 8):
        byte = binary_message[i:i+8]
        # Chuyển nhị phân sang số nguyên rồi sang ký tự
        char = chr(int(byte, 2))
        
        # Nếu gặp ký tự kết thúc (tương ứng với dấu hiệu kết thúc ở file encrypt)
        # Lưu ý: Bạn có thể cần điều chỉnh điều kiện dừng tùy theo cách đánh dấu
        if char == '\0': 
            break
        message += char
        
    return message

def main():
    # Kiểm tra tham số dòng lệnh
    if len(sys.argv) != 2:
        print("Usage: python decrypt.py <encoded_image_path>")
        return
    
    encoded_image_path = sys.argv[1]
    decoded_message = decode_image(encoded_image_path)
    print("Decoded message:", decoded_message)

if __name__ == "__main__":
    main()