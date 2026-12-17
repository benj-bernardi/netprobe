import ipaddress

def pyscan():
    while True: 
        print("---- Pyscan ----")
        ipaddr = input("IP: ")

        try:
            ip = ipaddress.ip_address(ipaddr)
            print(f"Valid IP: {ip}")
        except ValueError:
            print("Invalid IP, try again.")

pyscan()
