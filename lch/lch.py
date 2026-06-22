import http.server
import socketserver
import os
import ssl  # 1. Import the SSL module

PORT = 8000
stoken = "@X_F$Ao?P48G!"

class CustomRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        client_password = self.headers.get('X-Auth-Token')
        
        if client_password != stoken:
            print("[SERVER] Blocked an unauthorized access attempt!")
            self.send_response(401)
            self.end_headers()
            self.wfile.write(b"Missing access key!")
            return

        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        decoded_data = post_data.decode('utf-8')
        print(f"\n [SERVER] Executing: '{decoded_data}'")

        try:
            exec(decoded_data)
        except Exception as e:
            print(f"Error executing code: {e}")
        
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Code executed successfully!")

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), CustomRequestHandler) as httpd:
    
    # 2. Create an SSL Context
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    
    # 3. Load the certificate and key you generated in Step 1
    context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
    
    # 4. Wrap the server socket with SSL
    httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
    
    print(f"🔒 Secure HTTPS Server running on port {PORT}...")
    httpd.serve_forever()
