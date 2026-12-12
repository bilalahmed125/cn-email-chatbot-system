from socket import * 
import sqlite3

def database_Connection_Creation():
    connection=sqlite3.connect("Email_Database.db")
    cursor=connection.cursor()

    cursor.execute("""create table if not exists Users(
                      User_Id integer Primary key autoincrement,
                      Email text unique not null,
                      Password text not null)""")

    cursor.execute("""create table if not exists Emails(
                      Email_Id integer primary key autoincrement,
                      Sender_Email text not null,
                      Recepient_Email text not null,
                      Email_Subject text not null,
                      Message text not null,
                      Sent_Time timestamp default current_timestamp)""")

    connection.commit()
    connection.close()


def register_User(email,password):
    connection=sqlite3.connect("Email_Database.db")
    cursor=connection.cursor()

    email=email.strip().lower()
    cursor.execute("select * from users where Email=?",(email,))
    existing_user=cursor.fetchone()
    if existing_user:
        connection.close()
        return "Email ALready Registered"
    cursor.execute("insert into Users (Email,Password) values  (?,?)",(email,password))

    connection.commit()
    connection.close()

    return "User Registered Successfully!"

def login_User(email,password):
    connection=sqlite3.connect("Email_Database.db")
    cursor=connection.cursor()

    email=email.strip().lower()
    cursor.execute("Select Password from Users where Email=?",(email,))
    user=cursor.fetchone()
    connection.close()

    if user is None:
        return False
    if user[0]==password:
        return True

    return False

database_Connection_Creation()
portNumber = 10010 
serverSocket = socket(AF_INET,SOCK_STREAM) 
serverSocket.bind(("", portNumber)) 
serverSocket.listen(1) 
print("\n\t EMAIL SERVER IS READY!!!\n") 

while True: 
    connectionSocket, addr = serverSocket.accept() 
    print(f"Connection established with {addr}") 
    
    while True:             # Keep reading it until client closes connection (perssisstent connnection)         
        data = connectionSocket.recv(2048).decode() 
        if not data:        #client closed the window or discconnected
            print("Connection Broken")
            break;
        
        splitMSG = data.split('|#|,|') 
        requestType=splitMSG[0]

        if requestType=="Register":
            email   = splitMSG[1]
            password = splitMSG[2]

            result=register_User(email,password)

            connectionSocket.send(result.encode())

        elif requestType=="Login":
            email = splitMSG[1]
            password = splitMSG[2]

            result=login_User(email,password)

            if result:
                connectionSocket.send("Login Successfull!".encode())
            else:
                connectionSocket.send("Invalid Credentials!".encode())

        else:
            connectionSocket.send("Invalid Request!".encode())

    connectionSocket.close()