import random
import tornado.ioloop
import tornado.web
import tornado.websocket

class WebSocketServer(tornado.websocket.WebSocketHandler):
    clients = set()

    def open(self):
        # Thêm client mới vào tập hợp khi có kết nối
        WebSocketServer.clients.add(self)

    def on_close(self):
        # Loại bỏ client khỏi tập hợp khi ngắt kết nối
        WebSocketServer.clients.remove(self)

    @classmethod
    def send_message(cls, message: str):
        # Gửi thông điệp tới tất cả các client đang kết nối
        print(f"Sending message {message} to {len(cls.clients)} client(s).")
        for client in cls.clients:
            client.write_message(message)

class RandomWordSelector:
    def __init__(self, word_list):
        self.word_list = word_list

    def sample(self):
        # Chọn ngẫu nhiên một từ trong danh sách
        return random.choice(self.word_list)

def main():
    # Cấu hình ứng dụng Tornado
    app = tornado.web.Application(
        [(r"/websocket/", WebSocketServer)],
        websocket_ping_interval=10,
        websocket_ping_timeout=30,
    )
    app.listen(8888)

    io_loop = tornado.ioloop.IOLoop.current()

    # Khởi tạo bộ chọn từ ngẫu nhiên
    word_selector = RandomWordSelector(['apple', 'banana', 'orange', 'grape', 'melon'])

    # Thiết lập tác vụ chạy định kỳ mỗi 3000ms (3 giây)
    periodic_callback = tornado.ioloop.PeriodicCallback(
        lambda: WebSocketServer.send_message(word_selector.sample()), 3000
    )
    periodic_callback.start()

    # Khởi động vòng lặp sự kiện
    io_loop.start()

if __name__ == "__main__":
    main()