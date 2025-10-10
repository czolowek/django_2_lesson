# server.py
from http.server import BaseHTTPRequestHandler, HTTPServer

class SimpleServer(BaseHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        self.html_template = None
        self.data = {}
        super().__init__(*args, **kwargs)

    def do_GET(self):
        if self.path == "/":
            html = self.html_template.format(**self.data)
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(html.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

def run_server(host: str, port: int, html_template: str, data: dict):
    def handler(*args, **kwargs):
        srv = SimpleServer(*args, **kwargs)
        srv.html_template = html_template
        srv.data = data
        return srv

    server = HTTPServer((host, port), handler)
    print(f"Сервер запущено: http://{host}:{port}")
    server.serve_forever()
