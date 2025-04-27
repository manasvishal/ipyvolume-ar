import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
import ssl


def main():
    os.system("openssl req -nodes -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -subj '/CN=mylocalhost'")
    port = 9876  # Use a higher non-privileged port
    try:
        httpd = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
        httpd.socket = ssl.wrap_socket(httpd.socket, keyfile='key.pem', certfile="cert.pem", server_side=True)
        print(f"Server running on https://0.0.0.0:{port}")
        httpd.serve_forever()
    except PermissionError:
        print(f"Permission denied for port {port}. Try running with sudo or use a port number above 1024.")


if __name__ == "__main__":
    main()