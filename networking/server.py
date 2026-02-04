from http.server import BaseHTTPRequestHandler, HTTPServer

blocked_ips = {"127.0.0.1"}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        client_ip = self.client_address[0]

        if client_ip in blocked_ips:
            self.send_response(403)
            self.end_headers()
            self.wfile.write(b"Your IP is blocked")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Welcome, you are allowed")

server = HTTPServer(("localhost", 8000), Handler)
server.serve_forever()
