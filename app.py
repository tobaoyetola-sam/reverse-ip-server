from http.server import BaseHTTPRequestHandler, HTTPServer
import socket

# Define the log file
LOG_FILE = "/Users/chibuzorduru/Documents/logfile.txt"

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Get the origin IP address
        origin_ip = self.client_address[0]
        
        # Reverse the IP address
        reversed_ip = '.'.join(reversed(origin_ip.split('.')))
        
        # Log the reversed IP to the file
        with open(LOG_FILE, 'a') as log_file:
            log_file.write(f"{reversed_ip}\n")
        
        # Send the HTTP response
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(reversed_ip.encode('utf-8'))

def run(server_class=HTTPServer, handler_class=RequestHandler, port=8080):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting httpd server on port {port}...')
    httpd.serve_forever()

if __name__ == "__main__":
    run()
