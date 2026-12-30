import socket
from cli.py import HOST

# create socket
def scan_host():
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    except ValueError:
        print("Socket ERROR")


    s_host = socket.gethostbyname(HOST)
    s.connect(s_host, 30)

