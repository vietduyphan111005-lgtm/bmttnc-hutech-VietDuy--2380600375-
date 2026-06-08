import socket
import ssl
import threading

# Thông tin server
server_address = ('localhost', 12345)

def receive_data(ssl_socket):
    try:
        while True:
            # Nhận dữ liệu đã được giải mã tự động bởi lớp SSL
            data = ssl_socket.recv(1024)
            if not data:
                break
            print("Nhận:", data.decode('utf-8'))
    except:
        pass
    finally:
        # Dọn dẹp kết nối khi server đóng hoặc có lỗi
        ssl_socket.close()
        print("Kết nối đã đóng.")

# Tạo socket client
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Tạo SSL context
context = ssl.SSLContext(ssl.PROTOCOL_TLS)
context.verify_mode = ssl.CERT_NONE  # Bỏ qua xác thực chứng chỉ (dùng cho lab/local)
context.check_hostname = False       # Không kiểm tra tên máy chủ

# Thiết lập kết nối SSL
ssl_socket = context.wrap_socket(client_socket, server_hostname='localhost')
ssl_socket.connect(server_address)

# Bắt đầu một luồng để nhận dữ liệu từ server
receive_thread = threading.Thread(target=receive_data, args=(ssl_socket,))
receive_thread.start()
# Gửi dữ liệu lên server
try:
    while True:
        message = input("Nhập tin nhắn: ")
        # Dữ liệu được mã hóa trước khi gửi qua socket đã được bọc SSL
        ssl_socket.send(message.encode('utf-8'))
except KeyboardInterrupt:
    # Xử lý khi người dùng nhấn Ctrl+C để dừng chương trình
    pass
finally:
    # Đảm bảo socket luôn được đóng khi thoát
    ssl_socket.close()