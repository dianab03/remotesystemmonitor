import socket
import psutil
import json
import time

def start_server():
    host = '0.0.0.0' 
    port = 6000
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"System Monitor Server running on port {port}...")

    conn, addr = server_socket.accept()
    print(f"Connection from {addr}")

    try:
        while True:
            request = conn.recv(1024).decode()
            
            if request == "GET_STATS":
                stats = {
                    "cpu": psutil.cpu_percent(interval=None),
                    "ram_percent": psutil.virtual_memory().percent,
                    "ram_used": round(psutil.virtual_memory().used / (1024**3), 2), 
                    "ram_total": round(psutil.virtual_memory().total / (1024**3), 2),
                    "battery": psutil.sensors_battery().percent if psutil.sensors_battery() else "AC Power"
                }
                
                json_data = json.dumps(stats)
                conn.send(json_data.encode())
            
            elif request == "QUIT":
                break
                
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()
        server_socket.close()

if __name__ == '__main__':
    start_server()