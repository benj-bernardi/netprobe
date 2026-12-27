import socket

def pyscan(): 
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        except ValueError:
            print("Socket ERROR, try again.")

        try:
            print("---- Pyscan ----")
            hostname = input("Host: ")
        
        
            host_ip = socket.gethostbyname(hostname)
            port = input("Port: ")
            print("Connecting..")

            s.connect((host_ip, port))
        except ValueError:
            print("Invalid Host, try again.")

pyscan()
