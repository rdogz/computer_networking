from socket import *

N_TO_SEND = 10
# addressing information of target
IPADDR = '127.0.0.1'
# port being used by server
PORTNUM = 12000

# content of UDP packet as hex
PACKETDATA = bytes.fromhex("f1a525da11f6")

# SOCK_DGRAM specifies that this is UDP
clientSocket = socket(AF_INET, SOCK_DGRAM)

# connect the socket, think of it as connecting the cable to the address location
try:
    clientSocket.connect((IPADDR, PORTNUM))
    clientSocket.settimeout(1)

    # send packets
    for i in range(0, N_TO_SEND):
        clientSocket.send(PACKETDATA)
        try:
            response = clientSocket.recv(1024)
            print(f"response {i}")
        except timeout:
            print(f"packet {i} lost")

except OSError as e:
    print(f"Socket error: {e}")
    pass

finally:
    #close the socket
    clientSocket.close()
