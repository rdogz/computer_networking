from socket import *
from time import *

N_TO_SEND = 10
# addressing information of target
IP = '127.0.0.1'
# port being used by server
PORT = 12000

# SOCK_DGRAM specifies that this is UDP
clientSocket = socket(AF_INET, SOCK_DGRAM)

# connect the socket, think of it as connecting the cable to the address location
try:
    clientSocket.connect((IP, PORT))
    clientSocket.settimeout(1)

    # send packets
    for i in range(0, N_TO_SEND):
        
        
        clientSocket.send((f"{i} {time()}").encode("utf-8"))

        try:
            response = clientSocket.recv(1024)
            iteration, start = response.split()
            
            print(f"Packet {int(iteration)}, RTT: {(time() - float(start)):.6f} seconds")
        except timeout:
            print(f"Packet lost (Request time out)")

except OSError as e:
    print(f"Socket error: {e}")
    pass

finally:
    #close the socket
    clientSocket.close()
