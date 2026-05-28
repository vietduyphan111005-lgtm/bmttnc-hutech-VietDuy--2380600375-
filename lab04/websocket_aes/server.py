import tornado.ioloop
import tornado.web
import tornado.websocket
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# Khóa AES bí mật (phải là 16, 24, hoặc 32 bytes)
SECRET_KEY = b'sixteen byte key'

class AESWebSocketHandler(tornado.websocket.WebSocketHandler):
    def check_origin(self, origin):
        return True

    def open(self):
        print("Client connected")

    def on_message(self, message):
        print(f"Received message from client: {message}")
        
        try:
            # Khởi tạo AES chế độ CBC với IV bằng 16 byte 0 cho đơn giản (trong thực tế nên sinh ngẫu nhiên)
            iv = b'0000000000000000'
            cipher = AES.new(SECRET_KEY, AES.MODE_CBC, iv)
            
            # Đệm thông điệp (padding) và mã hóa
            padded_data = pad(message.encode('utf-8'), AES.block_size)
            encrypted_data = cipher.encrypt(padded_data)
            
            # Chuyển dữ liệu mã hóa sang Base64 để gửi qua websocket an toàn
            encrypted_b64 = base64.b64encode(encrypted_data).decode('utf-8')
            print(f"Encrypted message (Base64): {encrypted_b64}")
            
            # Gửi kết quả về cho client
            self.write_message(encrypted_b64)
        except Exception as e:
            print(f"Error encrypting message: {e}")
            self.write_message("Error: Unable to encrypt message.")

    def on_close(self):
        print("Client disconnected")

def make_app():
    return tornado.web.Application([
        (r"/ws", AESWebSocketHandler),
    ])

if __name__ == "__main__":
    app = make_app()
    app.listen(8888)
    print("Tornado WebSocket Server is running at ws://localhost:8888/ws")
    tornado.ioloop.IOLoop.current().start()
