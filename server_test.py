import http.server
import ssl
import os

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # Map requests for files in /js/ to files in the root directory
        if path.startswith('/js/'):
            file_name = path.split('/')[-1]
            if os.path.exists(file_name):
                return file_name
            
        return super().translate_path(path)
    
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

# Set up the server
server_address = ('', 8200)
httpd = http.server.HTTPServer(server_address, CustomHTTPRequestHandler)

# Configure SSL
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile='cert.pem', keyfile='key.pem')
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print(f"Server running at https://localhost:{server_address[1]}")
httpd.serve_forever()