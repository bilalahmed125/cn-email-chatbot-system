from socket import * 
 
portNumber = 10010 
serverSocket = socket(AF_INET,SOCK_STREAM) 
serverSocket.bind(("", portNumber)) 
serverSocket.listen(1) 
print("\n\t EMAIL SERVER IS READY!!!\n") 

# def register(email,password):
#     print("h")

while True: 
    connectionSocket, addr = serverSocket.accept() 
    print(f"Connection established with {addr}") 
    
    while True:             # Keep reading it until client closes connection (perssisstent connnection)         
        data = connectionSocket.recv(2048).decode() 
        if not data:        #client closed the window or discconnected
            print("Connection Broken")
            break;
        
        splitMSG = data.split('|#|,|') 
        email   = splitMSG[0]
        subject = splitMSG[1]
        message = splitMSG[2]
        
        print(message, '\n', email)

    connectionSocket.close()