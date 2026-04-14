import socket
if __name__ == "__main__":
    # defining the socket parameters
    host = "127.0.0.1"
    port = 8080
    totalclients = int(input('Enter number of clients: '))
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host,port))

#File Transfer Loop
    while True:
        filename = input('Input filenaem you want to send/transfer: ')

        try:
            fi = open(filename,'r')
            data = fi.read()
            if not data:
                break
            while data:
                sock.send(str(data).encode())
                data = fi.read()
            fi.close()
        except IOError:
            print("Invalid file name Please Try again")

