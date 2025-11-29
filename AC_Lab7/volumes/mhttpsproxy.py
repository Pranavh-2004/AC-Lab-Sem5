#!/usr/bin/env python3
import socket, ssl, sys
import threading
import pprint

# --- Configuration ---
PROXY_IP = '0.0.0.0'
PROXY_PORT = 443  # Proxy must listen on standard HTTPS port
REAL_SERVER_HOST = 'www.example.com'
REAL_SERVER_PORT = 443

# Server Context (Proxy <--- Browser)
context_server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
# Use the certificate you created in Task 2.c (must have SANs)
context_server.load_cert_chain('./server-certs/server.crt', './server-certs/server.key')

# Client Context (Proxy ---> Real Server)
context_client = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
context_client.load_default_certs(ssl.Purpose.SERVER_AUTH) # Trust standard CAs
context_client.check_hostname = True 

# --- Proxy Logic ---

def process_request(ssock_browser):
    try:
        # 1. READ REQUEST FROM BROWSER (PLAINTEXT at proxy level)
        request = ssock_browser.recv(2048)
        
        if not request:
            ssock_browser.close()
            return
            
        # FIX: Calculate the request line outside the f-string to avoid SyntaxError
        request_line = request.split(b'\r\n')[0]
        print(f"\n[PROXY] Captured Request: {request_line}")
        
        # 2. TLS Connection to Real Server
        sock_server = socket.create_connection((REAL_SERVER_HOST, REAL_SERVER_PORT))
        ssock_server = context_client.wrap_socket(sock_server, server_hostname=REAL_SERVER_HOST)
        
        # 3. FORWARD REQUEST
        ssock_server.sendall(request)
        
        # 4. RECEIVE RESPONSE FROM REAL SERVER
        response = ssock_server.recv(2048)
        
        # 5. FORWARD RESPONSE to Browser
        while response:
            ssock_browser.sendall(response)
            response = ssock_server.recv(2048)

        ssock_server.close()
        
    except Exception as e:
        print(f"[PROXY] Connection handling failed: {e}")
    finally:
        # Ensure the browser socket is closed
        if 'ssock_browser' in locals() and ssock_browser:
            ssock_browser.close()

# --- Main Listener ---
def run_proxy():
    sock_listen = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Try using the standard HTTPS port 443
    try:
        sock_listen.bind((PROXY_IP, PROXY_PORT))
    except OSError as e:
        if e.errno == 98:
            print(f"[PROXY] ERROR: Port {PROXY_PORT} already in use. Try killing the old process or changing the port.")
            sys.exit(1)
        raise e

    sock_listen.listen(5)
    print(f"[PROXY] Listening on {PROXY_IP}:{PROXY_PORT}...")

    while True:
        newsock, fromaddr = sock_listen.accept()
        try:
            # Wrap the incoming TCP socket with the SERVER context (This is where the browser connects)
            ssock_browser = context_server.wrap_socket(newsock, server_side=True)
            print(f"\n[PROXY] TLS Handshake SUCCESS from {fromaddr[0]}")
            
            # Use threading to handle the request so the main loop can accept new clients
            client_thread = threading.Thread(target=process_request, args=(ssock_browser,))
            client_thread.start()
            
        except ssl.SSLError as e:
            # This happens if the browser handshake fails (e.g., unexpected EOF)
            print(f"[PROXY] TLS Handshake FAILED from {fromaddr[0]}: {e}")
            newsock.close()
        except Exception as e:
            print(f"[PROXY] General Error: {e}")
            newsock.close()

if __name__ == "__main__":
    import os
    # Ensure the script runs from /volumes to find certificates correctly
    os.chdir(os.path.dirname(os.path.abspath(__file__))) 
    run_proxy()
