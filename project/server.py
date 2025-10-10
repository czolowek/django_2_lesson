from http.server import BaseHTTPRequestHandler, HTTPServer

class SimpleServer(BaseHTTPRequestHandler):
    routes = {}

    def do_GET(self):
        if self.path in self.routes:
            html, mime = self.routes[self.path]
            self.send_response(200)
            self.send_header("Content-type", mime)
            self.end_headers()
            self.wfile.write(html.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

def run_server(host, port, routes):
    handler = SimpleServer
    handler.routes = routes
    print(f"Сервер запущено: http://{host}:{port}")
    HTTPServer((host, port), handler).serve_forever()
