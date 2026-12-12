from socket import * 
import sqlite3
import threading 
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()               #load gemini api key from the local env file
api_key = os.getenv("GEMINI_API_KEY")   

gemini_client = genai.Client(api_key=api_key) if api_key else None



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
    
    cursor.execute("""create table if not exists ChatHistory(
                      Chat_Id integer primary key autoincrement,
                      User_Email text not null,
                      User_Prompt text not null,
                      Bot_Reply text not null,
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

def save_Email(sender_email, receipient_email, subject, message):       #this function will save the email in the database and return success or failure message
    connection = sqlite3.connect("Email_Database.db")
    cursor = connection.cursor()

    sender = sender_email.strip().lower()
    receipient = receipient_email.strip().lower()

    cursor.execute("SELECT * FROM Users WHERE Email = ?", (receipient,))     #Checks if the receipient email is registered or not
    if cursor.fetchone() is None:               
        connection.close()
        return "Receipient Email Doest NOT EXIST!"
    cursor.execute("INSERT into Emails (Sender_Email, Recepient_Email, Email_Subject, Message) values (?, ?, ?, ?)",
                    (sender, receipient, subject, message))
    connection.commit()
    connection.close()

    return "Email Sent!"                #Success mesg return

def getEmails(user_email, requestType):
    connection = sqlite3.connect('Email_Database.db')
    cursor = connection.cursor()

    user_email = user_email.strip().lower()

    if requestType == 'ViewReceived':
        cursor.execute(
            'Select Sender_Email, Email_Subject, Message, Sent_Time from Emails ' \
        'where Recepient_Email = ? Order by email_id DESC',
            (user_email,)
        )
    elif requestType == 'ViewSent':
        cursor.execute(
            'Select Recepient_Email, Email_Subject, Message, Sent_Time from Emails ' 
            'where Sender_Email = ? Order by email_id DESC',
            (user_email,)
        )

    emails = cursor.fetchall()
    connection.close()

    if not emails:
        return "No Emails Found!"

    formatted_emails = []
    label = 'From' if requestType == 'ViewReceived' else 'To'
    for email in emails:
        otherPerson, subject, message, sent_time = email
        record = f'{otherPerson}|#|,|{subject}|#|,|{message}|#|,|{sent_time}'
        formatted_emails.append(record)
    return '||NEXT_EMAIL||'.join(formatted_emails)


def HandleClient(connectionSocket, addr):
    print(f"Connection established with {addr}") 
    while True:
        try:
            data = connectionSocket.recv(2048).decode()
            if not data:
                print(f'Connection Broken with {addr}')
                break
            splitMSG = data.strip().split('|#|,|')
            requestType = splitMSG[0]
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
            
            elif requestType=="Send":
                sender_email = splitMSG[1]
                receipient_email = splitMSG[2]
                subject = splitMSG[3]
                message = splitMSG[4]
    
                result=save_Email(sender_email, receipient_email, subject, message)
    
                connectionSocket.send(result.encode())
    
            elif requestType=="ViewReceived":
                user_email = splitMSG[1]
                result = getEmails(user_email, 'ViewReceived')
                connectionSocket.send(result.encode())
    
            elif requestType=="ViewSent":
                user_email = splitMSG[1]
                result = getEmails(user_email, 'ViewSent')
                connectionSocket.send(result.encode())
    
            else:
                connectionSocket.send("Invalid Request!".encode())
        except Exception as e:
            print(f"Client {addr} error: {e}")
            break
    connectionSocket.close()

def askGemini(user_email,prompt):
    if not gemini_client:
        return "Gemini API key not configured!"
    try:
        connection = sqlite3.connect("Email_Database.db")
        cursor = connection.cursor()
        
        cursor.execute(
            "SELECT User_Prompt, Bot_Reply FROM ChatHistory WHERE User_Email = ? ORDER BY Chat_Id DESC LIMIT 5",
            (user_email.strip().lower(),)
        )

        recentRows = cursor.fetchall()
        connection.close()

        recentRows.reverse()                #reverse the chronological order (oldest -> newest)

        conversation = ""
        for old_prompt, old_reply in recentRows:
            conversation += f"User: {old_prompt}\nAssistant: {old_reply}\n\n"

        fullPrompt=(
            f"Previous conversation:\n{conversation}\n"
            f"Current User Message: {prompt}"
        )

        response = gemini_client.models.generate_content(
            model='gemini-3.5-flash-lite',
            contents = fullPrompt
        )
        return response.text.strip()
    
    except Exception as e:
        errorMsg = str(e)
        if '429' in errorMsg or "RESOURCE_EXHAUSTED" in errorMsg:
            return "Gemini API rate limit exceeded. Please try again later."
        return f"Error communicating with Gemini API: {errorMsg}"

def saveChat(user_email,user_prompt, bot_reply):
    connection = sqlite3.connect("Email_Database.db")
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO ChatHistory (User_Email, User_Prompt, Bot_Reply) VALUES (?, ?, ?)",
        (user_email.strip().lower(), user_prompt, bot_reply)
    )
    connection.commit()
    connection.close()

def getChatHistory(user_email):
    connection = sqlite3.connect("Email_Database.db")
    cursor = connection.cursor()
    cursor.execute(
        "SELECT User_Prompt, Bot_Reply FROM ChatHistory WHERE User_Email = ? ORDER BY Chat_Id ASC",
        (user_email.strip().lower(),)
    )
    chatHistory = cursor.fetchall()
    connection.close()

    if not chatHistory:
        return "NO_HISTORY"

    records = [f"{prompt}|#|,|{reply}" for prompt, reply in chatHistory]
    return "||NEXT_CHAT||".join(records)

def HandleGeminiClient(chatConn,addr):
    print(f'[CHATBOT] Connection established with {addr}')
    while True:
        try:
            data = chatConn.recv(4096).decode().strip()
            if not data:
                print(f'[CHATBOT] Connection Broken with {addr}')
                break
            parts = data.split('|#|,|',2)
            action = parts[0]

            if action == 'LoadChat':
                user_email = parts[1]
                history = getChatHistory(user_email)
                chatConn.send(history.encode())
            elif action == 'AskChat':
                user_email = parts[1]
                prompt = parts[2]
                reply = askGemini(user_email,prompt)
                saveChat(user_email,prompt, reply)
                chatConn.send(reply.encode())
        except Exception as e:
            print(f'[CHATBOT] Client {addr} error: {e}')
            break
    chatConn.close()

def startChatbotServer():
    chatPort = 10055
    chatServerSocket = socket(AF_INET,SOCK_STREAM)
    chatServerSocket.bind(('',chatPort))
    chatServerSocket.listen(5)
    print(f"\t CHATBOT SERVER IS READY ON PORT {chatPort} !!!!\n")

    while True:
        chatConn,addr = chatServerSocket.accept()
        threading.Thread(target=HandleGeminiClient, args = (chatConn,addr),daemon = True).start()

def startEmailServer():
    portNumber = 10010 
    serverSocket = socket(AF_INET,SOCK_STREAM) 
    serverSocket.bind(("", portNumber)) 
    serverSocket.listen(5) 
    print(f"\n\t EMAIL SERVER IS READY ON PORT {portNumber}!!!\n") 

    while True: 
        connectionSocket, addr = serverSocket.accept()      #main thread only accepst new clients
        clientThread = threading.Thread(target = HandleClient, args = (connectionSocket, addr), daemon=True)
        clientThread.start()


database_Connection_Creation()
threading.Thread(target=startEmailServer,daemon=True).start()
startChatbotServer()
