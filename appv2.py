from http.server import BaseHTTPRequestHandler, HTTPServer
import mysql.connector

# MySQL database configuration
DB_CONFIG = {
    'host': 'carbon-test.cjw8444k8a49.us-east-2.rds.amazonaws.com',
    'user': 'admin',
    'password': 'sEtWSSCMPZ46DKWBag0S',
    'database': 'carbon-test'  # Replace with your database name
}

# Function to create the database table if it doesn't exist
def create_table():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INT AUTO_INCREMENT PRIMARY KEY,
            original_ip VARCHAR(255) NOT NULL,
            reversed_ip VARCHAR(255) NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Initialize the table
create_table()

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            # Get the origin IP address
            origin_ip = self.client_address[0]
            
            # Reverse the IP address
            reversed_ip = '.'.join(reversed(origin_ip.split('.')))
            
            # Log the reversed IP to the database
            log_to_database(origin_ip, reversed_ip)
            
            # Send the HTTP response
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(reversed_ip.encode('utf-8'))
            
            # Print to console for debugging
            print(f"Logged reversed IP: {reversed_ip}")

        except Exception as e:
            # Handle any errors
            self.send_response(500)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            error_message = f"Error: {str(e)}"
            self.wfile.write(error_message.encode('utf-8'))
            
            # Print the error to the console for debugging
            print(error_message)

def log_to_database(original_ip, reversed_ip):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO logs (original_ip, reversed_ip)
        VALUES (%s, %s)
    ''', (original_ip, reversed_ip))
    conn.commit()
    conn.close()

def run(server_class=HTTPServer, handler_class=RequestHandler, port=8080):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting httpd server on port {port}...')
    httpd.serve_forever()

if __name__ == "__main__":
    run()
