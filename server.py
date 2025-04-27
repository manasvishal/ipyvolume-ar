import sys
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
import ssl


def main(args=sys.argv):
	os.system("openssl req -nodes -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -subj '/CN=mylocalhost'")
	
	# Take port as input, default to 8000 if not provided
	port = 8000
	if len(args) > 1:
		try:
			port = int(args[1])
		except ValueError:
			print(f"Invalid port number: {args[1]}. Using default port 8000.")
	
	httpd = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
	httpd.socket = ssl.wrap_socket(httpd.socket, keyfile='key.pem', certfile="cert.pem", server_side=True)
	print(f"Server running on https://localhost:{port}")
	httpd.serve_forever()


if __name__ == "__main__":
	main()
    


# def get_free_port(start_port=8000, max_port=9000):
# 	"""Find a free port in the given range."""
# 	for port in range(start_port, max_port):
# 		with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
# 			result = sock.connect_ex(('0.0.0.0', port))
# 			if result != 0:  # Port is available if connect fails
# 				return port
# 	raise RuntimeError("Could not find an open port between {start_port} and {max_port}")


# def main(args=sys.argv):
# 	os.system("openssl req -nodes -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -subj '/CN=mylocalhost'")
# 	port = get_free_port()
# 	httpd = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
# 	httpd.socket = ssl.wrap_socket(httpd.socket, keyfile='key.pem', certfile="cert.pem", server_side=True)
# 	print(f"Server running on https://0.0.0.0:{port}")
# 	httpd.serve_forever()


# if __name__ == "__main__":
# 	main()