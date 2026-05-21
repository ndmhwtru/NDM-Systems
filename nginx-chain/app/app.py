from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Python 3 http.server нормализует заголовки, но для надежности проверяем оба варианта
        xff = self.headers.get('X-Forwarded-For') or self.headers.get('x-forwarded-for', 'Not set')
        response = {"X-Forwarded-For": xff}
        
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(response, indent=2).encode())

    def log_message(self, format, *args):
        pass  # Отключаем логи для чистоты вывода в терминале

if __name__ == '__main__':
    print("🚀 Backend app running on port 80")
    HTTPServer(('0.0.0.0', 80), AppHandler).serve_forever()
