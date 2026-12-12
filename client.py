from socket import *
import tkinter as tk
from tkinter import messagebox

# region SERVER INITIALIZATION

serverName= gethostname()  #this is the Host Name resolution where the host name(computer name) is used to get the IP address of the server.
#We will use this concept in our demo when we will be running the server and client on different computers in the same network
# gethostname() will only work when client and sevrer are running on the same machine.

serverPort=10010

clientSocket=socket(AF_INET,SOCK_STREAM)
clientSocket.connect((serverName,serverPort))

# endregion

# region Interfaces

def loginInterface():
    loginPage=tk.Frame(root)
    loginPage.pack()
    root.title("Login and Register")
    # loginPage.title("Login")
    # loginPage.geometry("600x600")

    tk.Label(loginPage,text="Welcome!",font=("Arial",20,"bold")).pack(pady=20)

    tk.Label(loginPage,text="Email: ",font=("Arial",15,"bold")).pack(pady=5)
    emailField=tk.Entry(loginPage,width=35)
    emailField.pack()

    tk.Label(loginPage,text="Password: ",font=("Arial",15,"bold")).pack(pady=5)
    passwordField=tk.Entry(loginPage,width=35,show="*")
    passwordField.pack()

    loginButton=tk.Button(loginPage,text="Login",command=lambda:loginUser(emailField.get(),passwordField.get(),loginPage))
    loginButton.pack(pady=20)

    registerButton=tk.Button(loginPage,text="Register",command=lambda:registerInterface(loginPage))
    registerButton.pack(pady=5)

def registerInterface(mainMenu):
    mainMenu.pack_forget()
    registerPage=tk.Frame(root)
    registerPage.pack()
    root.title("Register New User")
    # registerPage.title("Register")
    # registerPage.geometry("600x600")

    tk.Label(registerPage,text="Create New Account!",font=("Arial",20,"bold")).pack(pady=20)

    tk.Label(registerPage,text="Email: ",font=("Arial",15,"bold")).pack(pady=5)
    emailField=tk.Entry(registerPage,width=35)
    emailField.pack()

    tk.Label(registerPage,text="Password: ",font=("Arial",15,"bold")).pack(pady=5)
    passswordField=tk.Entry(registerPage,width=35,show="*")
    passswordField.pack()

    registerButton=tk.Button(registerPage,text="Register",command=lambda:registerUser(emailField.get(),passswordField.get(),registerPage))
    registerButton.pack()

    backButton=tk.Button(registerPage,text="Back",command=lambda:registerPage.destroy() or mainMenu.pack() or root.title("Login and Register"))
    backButton.pack()


def mainMenu(user_email):
    mainMenu=tk.Frame(root)
    mainMenu.pack()
    root.title("Main Menu")

    heading = tk.Label(mainMenu, text=f"WELCOME! {user_email}", font=("Arial", 18))
    heading.pack(pady=20)

    sendEmailButton = tk.Button(mainMenu, text="1. Send Email", command=lambda:emailInterface(mainMenu,user_email))
    sendEmailButton.pack(pady=5)

    viewMessageButton = tk.Button(mainMenu, text="2. View Emails", command=lambda:viewEmails(mainMenu,user_email))
    viewMessageButton.pack(pady=5)

    exitButton = tk.Button(mainMenu, text="3. Logout", command=lambda:loginInterface() or mainMenu.destroy())
    exitButton.pack(pady=5)

def emailInterface(mainMenu, user_email, prefillRecepientEmail=''):
    mainMenu.pack_forget()
    emailPage = tk.Frame(root)
    emailPage.pack()
    root.title("Compose Email" if not prefillRecepientEmail else "Reply To Email")
    root.geometry("500x600")
    # emailPage.title("Compose Email")
    # emailPage.geometry('600x600')

    # RECEIPEINT EMAIL ENTRY
    tk.Label(emailPage, text = "Recepient Email: ", font = ('Arial',15,'bold')).pack(pady = 5)
    recepientEmailField = tk.Entry(emailPage, width = 35)
    # recepientEmailField.insert(0,"Enter Recepient Email (example: moiz@gmail.com)")
    recepientEmailField.pack()
    # recepientEmail = recepientEmailField.get()
    
    if prefillRecepientEmail:           #prefill recepient email if opened from reply button
        recepientEmailField.insert(0, prefillRecepientEmail)
        recepientEmailField.config(state='readonly')  #disable editing if prefilled

    # Subject
    tk.Label(emailPage, text = 'Subject(Optional): ').pack(pady = 5)
    emailSubjectField = tk.Entry(emailPage, width = 35)
    # emailSubjectField.insert(0,"Enter a Subject here (Optional)")
    emailSubjectField.pack()
    # emailSubject = emailSubjectField.get()

    # Message
    tk.Label(emailPage, text = 'Message: ').pack(pady = 5)
    messageInput = tk.Text(emailPage, width = 35, height = 9)
    # messageInput.insert(0,"Enter the Message here.")
    messageInput.pack()
    # emailMessage = messageInput.get()

    def goBack():
        emailPage.destroy()
        if root.title() == "Reply To Email":
            root.title("View Emails")
            root.geometry("800x700")
        else:
            root.title("Main Menu")
            root.geometry("500x600")
        mainMenu.pack()

    # Send Button
    sendButton = tk.Button(
        emailPage, text = 'Send Email!',state = 'disabled',
        command = lambda: sendEmail(
            user_email,
            recepientEmailField.get().strip(),
            emailSubjectField.get().strip() or "(No Subject)",
            messageInput.get("1.0", tk.END).strip(),
            emailPage,
            mainMenu,
            isReply = bool(prefillRecepientEmail)  #passess true if prefillRecepientEmail isnt empty
        )
    )
    sendButton.pack(pady = 15)

    backButton = tk.Button(
    emailPage,
    text='← Back', command=lambda: goBack(),
    padx=15, pady=5, font=('Arial', 11, 'bold'),
    bg='#34495E', fg='white', cursor='hand2')
    backButton.pack(pady = 10)

    def validateFields(event=None):
        recipient = recepientEmailField.get().strip()
        message = messageInput.get("1.0", tk.END).strip()

        if recipient and message:
            sendButton.config(state="normal")
        else:
            sendButton.config(state="disabled")

    recepientEmailField.bind("<KeyRelease>", validateFields)
    messageInput.bind("<KeyRelease>", validateFields)

# endregion

def sendEmail(senderEmail, recipientEmail, subject, message, emailPage, mainMenu,isReply = False):
    data = f'Send|#|,|{senderEmail}|#|,|{recipientEmail}|#|,|{subject}|#|,|{message}'  #combine recepient email, subject and data with custom delimeter 
    try:

        clientSocket.send(data.encode())                            #SEND data TO THE SERVER
        response = clientSocket.recv(2048).decode()
        if response == "Email Sent!":               #if email sent successfully then show success message and go back to main menu
            messagebox.showinfo("Email Delivery Success", "EMAIL SUCCESSFULLY DELIVERED!")
            emailPage.destroy()
            if isReply:
                root.title("View Emails")
                root.geometry("800x700")
            else:
                root.title("Main Menu")
                root.geometry("500x600")
            mainMenu.pack()
        else:
            messagebox.showerror("Email Delivery FAILED!", response)    #this will keep the email page open so user can try again or edit the email and send it again

    except:
        messagebox.showerror("Email Delivery FAILED!", 'EMAIL COULDNT Be DELIVERED DUE To \n SOME ERROR!!!')
        emailPage.destroy()
        mainMenu.pack()

def loginUser(email,password,loginPage):
    email=email.strip()
    if email=="" or password=="":
        messagebox.showerror("Error","Please Fill all Fields")
        return

    data=f"Login|#|,|{email}|#|,|{password}"

    try:
        clientSocket.send(data.encode())
        response=clientSocket.recv(2048).decode()
        if response=="Login Successfull!":
            loginPage.destroy()
            mainMenu(email)

        else:
            messagebox.showerror("Login Failed",response)
    except:
        messagebox.showerror("Error","Could not Connect To Server!")

def registerUser(email,password,registerPage):
    email=email.strip()
    if email=="" or password=="":
        messagebox.showerror("Error","Please Fill all Fields")
        return

    data=f"Register|#|,|{email}|#|,|{password}"

    try:
        clientSocket.send(data.encode())
        response=clientSocket.recv(2048).decode()
        if response=="User Registered Successfully!":
            messagebox.showinfo("Registration Successfull",response)
            registerPage.destroy()
            loginInterface()
        else:
            messagebox.showerror("Registration Failed",response)
    except:
        messagebox.showerror("Error","Could Not Connect to Server!")


def viewEmails(mainMenu, user_email):
    mainMenu.pack_forget()
    viewMessagesPage = tk.Frame(root)
    viewMessagesPage.pack()
    root.title("View Emails")
    root.geometry("800x700")
    # viewMessagesPage.title("View Email")
    # viewMessagesPage.geometry('800x700')

    tk.Label(viewMessagesPage, text="Your Emails", font=('Arial', 15, 'bold')).pack(pady=10)

    def showReceived():
        receivedEmailsButton.config(bg='lightblue', state ='disabled')
        sentEmailsButton.config(bg='SystemButtonFace', state ='normal')

        messagesDisplay.config(state='normal')
        messagesDisplay.delete('1.0', tk.END)
        emailTypesLabel.config(text = "Emails Types: Received Emails")
        
        #messagesDisplay.insert(tk.END, "____REVEIVED EMAILS_____\n\n")
        try:
            data = f'ViewReceived|#|,|{user_email}'
            clientSocket.send(data.encode())
            response = clientSocket.recv(8192).decode()
            if response == "No Emails Found!":
                messagesDisplay.insert(tk.END, "No received Emails yet!")
            else:
                emails = response.split('||NEXT_EMAIL||')
                for email in emails:
                    otherPerson, subject, message, sent_time = email.split('|#|,|')

                    messagesDisplay.insert(tk.END, f"From: {otherPerson}   |   Time: {sent_time}\n")
                    messagesDisplay.insert(tk.END, f"\tSubject: {subject}\n")
                    messagesDisplay.insert(tk.END, f"Message: {message}\n")

                    replyButton = tk.Button(
                        messagesDisplay,
                        text="↩ Reply",
                        bg="#2E86C1", fg="white", font=('Arial', 9, 'bold'),
                        command=lambda sender=otherPerson: emailInterface(viewMessagesPage, user_email, prefillRecepientEmail=sender)
                    )
                    messagesDisplay.window_create(tk.END, window=replyButton)
                    messagesDisplay.insert(tk.END, '\n' + '-'*80 + '\n\n')

        except:
            messagesDisplay.insert(tk.END, "Error fetching received emails from the server.")

        messagesDisplay.config(state='disabled')
    
    def showSent():
        sentEmailsButton.config(bg = 'lightblue', state ='disabled')
        receivedEmailsButton.config(bg = 'SystemButtonFace', state ='normal')

        messagesDisplay.config(state='normal')
        messagesDisplay.delete('1.0', tk.END)
        emailTypesLabel.config(text = "Emails Types: Sent Emails")
        #messagesDisplay.insert(tk.END, "____SENT EMAILS_____\n\n")
        try:
            data = f'ViewSent|#|,|{user_email}'
            clientSocket.send(data.encode())
            response = clientSocket.recv(8192).decode()
            if response == "No Emails Found!":
                messagesDisplay.insert(tk.END, "No sent Emails yet!")
            else:
                emails = response.split("||NEXT_EMAIL||")
                for email in emails:
                    otherPerson, subject, message, sent_time = email.split("|#|,|")

                    messagesDisplay.insert(tk.END, f"To: {otherPerson}   |   Time: {sent_time}\n")
                    messagesDisplay.insert(tk.END, f"\tSubject: {subject}\n")
                    messagesDisplay.insert(tk.END, f"Message: {message}\n")
                    messagesDisplay.insert(tk.END, ("-" * 79) + "\n\n")
        except:
            messagesDisplay.insert(tk.END, "Error fetching sent emails from the server.")

        messagesDisplay.config(state='disabled')

    def backButton():
        viewMessagesPage.destroy()
        root.title("Main Menu")
        root.geometry("500x600")
        mainMenu.pack()

    receivedEmailsButton = tk.Button(viewMessagesPage, text = 'Received Emails', width = 20, command = showReceived)
    receivedEmailsButton.pack(pady = 5)

    sentEmailsButton = tk.Button(viewMessagesPage, text = 'Sent Emails', width = 20, command = showSent)
    sentEmailsButton.pack(pady = 5)

    emailTypesLabel = tk.Label(viewMessagesPage, text = "Emails Types: ", font = ('Arial', 12, 'bold'))
    emailTypesLabel.pack(anchor = 'w', padx =(40,0), pady = (0,0))

    #Text box to show emaisl
    messagesDisplay = tk.Text(viewMessagesPage, width = 90, height = 30, state = 'disabled')
    messagesDisplay.pack(pady = 13)

    # backButton = tk.Button(viewMessagesPage, text = 'Back', command = backButton, padx = 15, pady = 5)
    backButton = tk.Button(
    viewMessagesPage,
    text='← Back', command=backButton,
    padx=15, pady=5, font=('Arial', 11, 'bold'),
    bg='#34495E', fg='white', cursor='hand2')
    
    backButton.pack(pady = 10)

    showReceived()  # Show received emails by default when the page opens

def exit_app():
    root.destroy()

# region GUI (SIMPLE)

root = tk.Tk()
root.title("Email and Chatbot Application")
root.geometry("500x600")
loginInterface()
root.mainloop()
clientSocket.close()

# endregion