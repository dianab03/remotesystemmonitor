import socket
import json
import time
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def start_client():
    host = input("Enter Server IP: ")
    port = 6000

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client_socket.connect((host, port))
        
        while True:
            client_socket.send("GET_STATS".encode())
            
            data = client_socket.recv(4096).decode()
            if not data: break
            
            stats = json.loads(data)
            
            clear_screen()
            print("========================================")
            print(f"   REMOTE SYSTEM MONITOR: {host}      ")
            print("========================================")
            print(f" [CPU USAGE]    : {stats['cpu']}%")
            print(f" [RAM USAGE]    : {stats['ram_percent']}%")
            print(f" [RAM DETAILS]  : {stats['ram_used']} GB / {stats['ram_total']} GB")
            print(f" [POWER]        : {stats['battery']}")
            print("========================================")
            print(" Press Ctrl+C to exit")
            
            time.sleep(1) 

    except ConnectionRefusedError:
        print("Could not connect to server.")
    except KeyboardInterrupt:
        client_socket.send("QUIT".encode())
        print("\nDisconnected.")
    finally:
        client_socket.close()

if __name__ == '__main__':
    start_client()