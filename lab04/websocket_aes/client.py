import tornado.ioloop
import tornado.websocket
import base64
from tornado.gen import coroutine
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

SECRET_KEY = b'sixteen byte key'
IV = b'0000000000000000'

@coroutine
def main():
    # Kết nối tới server
    try:
        conn = yield tornado.websocket.websocket_connect("ws://localhost:8888/ws")
        print("Connected to server.")
    except Exception as e:
        print(f"Failed to connect: {e}")
        return

    while True:
        # Nhập tin nhắn từ bàn phím
        message = input("\nEnter message to send (or 'exit' to quit): ")
        if message.lower() == 'exit':
            conn.close()
            break
            
        # Gửi thông điệp tới server
        conn.write_message(message)
        print(f"Sent: {message}")
        
        # Nhận tin nhắn từ server
        msg = yield conn.read_message()
        if msg is None:
            print("Connection closed by server.")
            break
            
        print(f"Received from server (Base64 AES cipher): {msg}")
        
        # Giải mã chuỗi nhận được để kiểm chứng
        try:
            encrypted_data = base64.b64decode(msg)
            cipher = AES.new(SECRET_KEY, AES.MODE_CBC, IV)
            decrypted_padded_data = cipher.decrypt(encrypted_data)
            decrypted_data = unpad(decrypted_padded_data, AES.block_size)
            
            print(f"Decrypted message: {decrypted_data.decode('utf-8')}")
        except Exception as e:
            print(f"Failed to decrypt message: {e}")

if __name__ == "__main__":
    try:
        tornado.ioloop.IOLoop.current().run_sync(main)
    except KeyboardInterrupt:
        print("\nExiting...")
