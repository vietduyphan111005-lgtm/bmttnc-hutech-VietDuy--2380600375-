import sys
from PIL import Image

def encode_image(image_path, message):
    # Mở ảnh gốc
    img = Image.open(image_path)
    width, height = img.size
    
    # Chuyển thông điệp sang dạng nhị phân (8 bit mỗi ký tự)
    # Thêm chuỗi '1111111111111110' để đánh dấu kết thúc thông điệp
    binary_message = ''.join(format(ord(char), '08b') for char in message)
    binary_message += '1111111111111110'
    
    data_index = 0
    # Duyệt qua từng pixel và từng kênh màu (RGB)
    for row in range(height):
        for col in range(width):
            pixel = list(img.getpixel((col, row)))
            
            for color_channel in range(3):
                if data_index < len(binary_message):
                    # Thay thế bit thấp nhất (LSB) của kênh màu bằng bit của thông điệp
                    pixel[color_channel] = int(format(pixel[color_channel], '08b')[:-1] + binary_message[data_index], 2)
                    data_index += 1
            
            img.putpixel((col, row), tuple(pixel))
            
            # Dừng nếu đã giấu hết thông điệp
            if data_index >= len(binary_message):
                break
        if data_index >= len(binary_message):
            break
            
    # Lưu ảnh đã giấu tin
    encoded_image_path = 'encoded_image.png'
    img.save(encoded_image_path)
    print("Steganography complete. Encoded image saved as", encoded_image_path)

def main():
    # Kiểm tra tham số dòng lệnh
    if len(sys.argv) != 3:
        print("Usage: python encrypt.py <image_path> <message>")
        return
    
    image_path = sys.argv[1]
    message = sys.argv[2]
    encode_image(image_path, message)

if __name__ == "__main__":
    main()