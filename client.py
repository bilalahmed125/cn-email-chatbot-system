from socket import *
import tkinter as tk
from tkinter import messagebox

# region COLOR THEME

BG_COLOR = "#202A35"
FRAME_COLOR = "#2B3745"
SECONDARY_COLOR = "#344456"

BUTTON_COLOR = "#496B8A"
BUTTON_HOVER = "#587C9D"

TEXT_COLOR = "#E5EAF0"
SECONDARY_TEXT = "#AAB7C5"

ENTRY_COLOR = "#19232E"
BORDER_COLOR = "#465566"

SUCCESS_COLOR = "#62CF93"
ERROR_COLOR = "#B56C6C"
HEADING_COLOR = "#C8E717"

GEMINI_BLUE = "#4285F4"
GEMINI_CYAN = "#669DF6"
GEMINI_ORANGE = "#F9AB00"
GEMINI_CORAL = "#F28B65"
GEMINI_RED = "#EA4335"

# endregion

# region Styling elements
def styleButton(button, primary=False):

    if primary:
        button.config(
            bg=BUTTON_COLOR,
            fg=TEXT_COLOR,
            activebackground=BUTTON_HOVER,
            activeforeground=TEXT_COLOR
        )

    else:
        button.config(
            bg=SECONDARY_COLOR,
            fg=TEXT_COLOR,
            activebackground=BUTTON_HOVER,
            activeforeground=TEXT_COLOR
        )
    button.config(
        relief="flat",
        bd=0,
        padx=12,
        pady=7,
        font=("Arial",10,"bold"),
        cursor="hand2",
        disabledforeground=TEXT_COLOR
    )


def styleLabel(label, heading=False):

    if heading:
        label.config(
            bg=FRAME_COLOR,
            fg=TEXT_COLOR,
            font=("Arial", 18, "bold")
        )

    else:
        label.config(
            bg=FRAME_COLOR,
            fg=SECONDARY_TEXT,
            font=("Arial", 11)
        )


def styleEntry(entry):

    entry.config(
        bg=ENTRY_COLOR,
        fg=TEXT_COLOR,
        insertbackground=TEXT_COLOR,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=BORDER_COLOR,
        highlightcolor=BUTTON_COLOR
    )
# endregion
# region SERVER INITIALIZATION

serverName= gethostname()  #this is the Host Name resolution where the host name(computer name) is used to get the IP address of the server.
#We will use this concept in our demo when we will be running the server and client on different computers in the same network
# gethostname() will only work when client and sevrer are running on the same machine.

serverPort=10010

clientSocket=socket(AF_INET,SOCK_STREAM)
clientSocket.connect((serverName,serverPort))

#below is the connection details for chatbot server 
chatPort = 10055
chatSocket = socket(AF_INET, SOCK_STREAM)
chatSocket.connect((serverName,chatPort))

# endregion

# region Interfaces

def loginInterface():
    loginPage = tk.Frame(root, bg=FRAME_COLOR)
    loginPage.pack(fill="both", expand=True)
    root.title("Login and Register")

    welcomeLabel = tk.Label(loginPage,text="Welcome!",font=("Arial", 20, "bold"),bg=FRAME_COLOR,fg=TEXT_COLOR)
    welcomeLabel.pack(pady=25)

    emailLabel = tk.Label(loginPage,text="Email:")
    styleLabel(emailLabel)
    emailLabel.pack(pady=5)

    emailField = tk.Entry(loginPage,width=35)
    styleEntry(emailField)
    emailField.pack(pady=5)
    emailField.bind("<Return>",lambda event:passwordField.focus())

    passwordLabel = tk.Label(loginPage,text="Password:")
    styleLabel(passwordLabel)
    passwordLabel.pack(pady=5)

    passwordField = tk.Entry(loginPage,width=35, show="*")
    styleEntry(passwordField)
    passwordField.pack(pady=5)
    passwordField.bind("<Return>",lambda event:loginUser(emailField.get(),passwordField.get(),loginPage))

    loginButton = tk.Button(loginPage,text="Login",command=lambda: loginUser(emailField.get(),passwordField.get(),loginPage))
    styleButton(loginButton, primary=True)
    loginButton.pack(pady=15)

    registerButton = tk.Button(loginPage,text="Register",command=lambda: registerInterface(loginPage))
    styleButton(registerButton)
    registerButton.pack(pady=5)

def registerInterface(mainMenu):
    mainMenu.pack_forget()
    registerPage = tk.Frame(root, bg=FRAME_COLOR)
    registerPage.pack(fill="both", expand=True)
    root.title("Register New User")
    # registerPage.title("Register")
    # registerPage.geometry("600x600")

    heading = tk.Label(registerPage,text="Create New Account!",bg=FRAME_COLOR,fg=TEXT_COLOR,font=("Arial", 20, "bold"))
    heading.pack(pady=25)

    emailLabel = tk.Label(registerPage,text="Email:")
    styleLabel(emailLabel)
    emailLabel.pack(pady=5)

    emailField = tk.Entry(registerPage,width=35)
    styleEntry(emailField)
    emailField.pack(pady=5)
    emailField.bind("<Return>",lambda event:passwordField.focus())

    passwordLabel = tk.Label(registerPage,text="Password:")
    styleLabel(passwordLabel)
    passwordLabel.pack(pady=5)

    passwordField = tk.Entry(registerPage,width=35,show="*")
    styleEntry(passwordField)
    passwordField.pack(pady=5)
    passwordField.bind("<Return>",lambda event: registerUser(emailField.get(),passwordField.get(),registerPage,mainMenu))

    registerButton = tk.Button(registerPage,text="Register",command=lambda: registerUser(emailField.get(),passwordField.get(),registerPage,mainMenu))
    styleButton(registerButton, primary=True)
    registerButton.pack(pady=15)

    backButton = tk.Button(registerPage,text="Back",command=lambda: registerPage.destroy() or mainMenu.pack(fill="both", expand=True) or root.title("Login and Register"))
    styleButton(backButton)
    backButton.pack(pady=5)


def mainMenu(user_email):
    mainMenu = tk.Frame(root, bg=FRAME_COLOR)
    mainMenu.pack(fill="both", expand=True)
    root.title("Main Menu")

    heading = tk.Label(mainMenu,text="WELCOME!",font=("Arial", 22, "bold"),bg=FRAME_COLOR,fg=TEXT_COLOR)
    heading.pack(pady=(45, 5))

    userLabel = tk.Label(mainMenu,text=user_email,font=("Arial", 11),bg=FRAME_COLOR,fg=SECONDARY_TEXT)
    userLabel.pack(pady=(0, 35))

    sendEmailButton = tk.Button(mainMenu,text="1. Send Email",width=25,command=lambda:emailInterface(mainMenu,user_email))
    styleButton(sendEmailButton, primary=True)
    sendEmailButton.pack(pady=10)

    viewMessageButton = tk.Button(mainMenu,text="2. View Emails",width=25,command=lambda:viewEmails(mainMenu,user_email))
    styleButton(viewMessageButton,primary=True)
    viewMessageButton.pack(pady=10)

    chatbotButton = tk.Button(mainMenu, text="3. AI Chatbot", width=25,command=lambda: chatBotInterface(mainMenu, user_email))
    styleButton(chatbotButton, primary=True)
    chatbotButton.pack(pady=10)

    logoutButton = tk.Button(mainMenu,text="4. Logout",width=25,command=lambda:mainMenu.destroy() or loginInterface())
    styleButton(logoutButton)
    logoutButton.pack(pady=10)

def emailInterface(mainMenu, user_email, prefillRecepientEmail=''):
    mainMenu.pack_forget()
    emailPage = tk.Frame(root,bg=FRAME_COLOR)
    emailPage.pack(fill="both", expand=True)
    root.title("Compose Email" if not prefillRecepientEmail else "Reply To Email")
    root.geometry("500x600")
    # emailPage.title("Compose Email")
    # emailPage.geometry('600x600')

    # RECEIPEINT EMAIL ENTRY
    recipientLabel = tk.Label(emailPage,text="Recipient Email:")
    styleLabel(recipientLabel)
    recipientLabel.pack(pady=5)
    
    recepientEmailField = tk.Entry(emailPage,width=35)
    styleEntry(recepientEmailField)
    recepientEmailField.pack(pady=5)
    recepientEmailField.bind("<Return>",lambda event: emailSubjectField.focus())
    # recepientEmailField.insert(0,"Enter Recepient Email (example: moiz@gmail.com)")
    
    if prefillRecepientEmail:           #prefill recepient email if opened from reply button
        recepientEmailField.insert(0, prefillRecepientEmail)
        recepientEmailField.config(state='readonly',readonlybackground=ENTRY_COLOR,fg=TEXT_COLOR)  #disable editing if prefilled

    # Subject
    subjectLabel = tk.Label(emailPage,text="Subject:")
    styleLabel(subjectLabel)
    subjectLabel.pack(pady=5)

    emailSubjectField = tk.Entry(emailPage,width=35)
    styleEntry(emailSubjectField)
    emailSubjectField.pack(pady=5)
    emailSubjectField.bind("<Return>",lambda event:messageInput.focus())
    # emailSubjectField.insert(0,"Enter a Subject here (Optional)")

    # Message
    messageLabel = tk.Label(emailPage, text="Message:")
    styleLabel(messageLabel)
    messageLabel.pack(pady=5)

    messageInput = tk.Text(emailPage,width=40,height=10,bg=ENTRY_COLOR,fg=TEXT_COLOR,
                           insertbackground=TEXT_COLOR,relief="flat",bd=0,highlightthickness=1,
                           highlightbackground=BORDER_COLOR,highlightcolor=BUTTON_COLOR,padx=8,pady=8)
    messageInput.pack(pady=5)
    # messageInput.insert(0,"Enter the Message here.")

    def goBack():
        emailPage.destroy()
        if root.title() == "Reply To Email":
            root.title("View Emails")
            root.geometry("800x700")
        else:
            root.title("Main Menu")
            root.geometry("500x600")
        mainMenu.pack(fill="both", expand=True)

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
            isReply=bool(prefillRecepientEmail)
        )
    )
    styleButton(sendButton, primary=True)
    sendButton.pack(pady = 15)

    backButton = tk.Button(
    emailPage,
    text='← Back', command=lambda: goBack(),
    padx=15, pady=5, font=('Arial', 11, 'bold'),
    bg='#34495E', fg='white', cursor='hand2')
    styleButton(backButton)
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


def chatBotInterface(mainMenu, user_email):
    mainMenu.pack_forget()
    chatPage = tk.Frame(root, bg=FRAME_COLOR)
    chatPage.pack(fill="both", expand=True)
    root.title("Gemini AI Chatbot")
    root.geometry('700x650')

    heading = tk.Label(chatPage, text="Gemini AI Assistant")
    styleLabel(heading, heading=True)
    heading.pack(pady=15)

    chatDisplay = tk.Text(chatPage, width=78, height=25, state="disabled", wrap="word",bg=ENTRY_COLOR,
                          fg=TEXT_COLOR,insertbackground=TEXT_COLOR,relief="flat", bd=0,highlightthickness=1,
                          highlightbackground=BORDER_COLOR,highlightcolor=BUTTON_COLOR,padx=10, pady=10)
    chatDisplay.pack(fill="both",expand=True,pady=8,padx=15)
    chatDisplay.tag_configure("You",foreground=SUCCESS_COLOR,font=("Arial", 10, "bold"))

    chatDisplay.tag_configure("GeminiBlue", foreground=GEMINI_BLUE, font=("Arial", 10, "bold"))
    chatDisplay.tag_configure("GeminiCyan", foreground=GEMINI_CYAN, font=("Arial", 10, "bold"))
    chatDisplay.tag_configure("GeminiOrange", foreground=GEMINI_ORANGE, font=("Arial", 10, "bold"))
    chatDisplay.tag_configure("GeminiCoral", foreground=GEMINI_CORAL, font=("Arial", 10, "bold"))
    chatDisplay.tag_configure("GeminiRed", foreground=GEMINI_RED, font=("Arial", 10, "bold"))

    def insertGeminiLabel():
        chatDisplay.insert(tk.END, "G", "GeminiBlue")
        chatDisplay.insert(tk.END, "e", "GeminiCyan")
        chatDisplay.insert(tk.END, "m", "GeminiOrange")
        chatDisplay.insert(tk.END, "i", "GeminiOrange")
        chatDisplay.insert(tk.END, "n", "GeminiCoral")
        chatDisplay.insert(tk.END, "i", "GeminiRed")
        chatDisplay.insert(tk.END, ": ", "GeminiRed")

    def loadHistory():
        try:
            chatSocket.send(f'LoadChat|#|,|{user_email}'.encode())
            response = chatSocket.recv(18000).decode()

            if response != 'NO_HISTORY':
                chatDisplay.config(state='normal')
                for item in response.split("||NEXT_CHAT||"):
                    if "|#|,|" in item:
                        saved_prompt, saved_reply = item.split("|#|,|", 1)
                        chatDisplay.insert(tk.END, "You: ", "You")
                        chatDisplay.insert(tk.END, f"{saved_prompt}\n")

                        insertGeminiLabel()
                        chatDisplay.insert(tk.END, f"{saved_reply}\n" + ("-" * 70) + "\n\n")
                chatDisplay.see(tk.END)
                chatDisplay.config(state='disabled')
        except:
                pass
    promptEntry = tk.Entry(chatPage, width=55, font=("Arial", 11))
    styleEntry(promptEntry)
    promptEntry.pack(pady=8)

    def sendPrompt(event=None):
        prompt = promptEntry.get().strip()
        if not prompt:
            return

        promptEntry.delete(0,tk.END)
        chatDisplay.config(state='normal')
        chatDisplay.insert(tk.END, "You: ", "You")
        chatDisplay.insert(tk.END, f"{prompt}\n")
        chatDisplay.see(tk.END)
        chatDisplay.config(state='disabled')
        root.update()      #show your message immediately while waiting for geminni
        
        try:
            chatSocket.send(f"AskChat|#|,|{user_email}|#|,|{prompt}".encode())
            aiReply = chatSocket.recv(8900).decode()
        except:
            aiReply = 'ERROR COULDNT CONNECT TO CHATBOT SERVER'

        chatDisplay.config(state='normal')
        insertGeminiLabel()
        chatDisplay.insert(tk.END, f"{aiReply}\n" + ('-'*79) + '\n\n')
        chatDisplay.see(tk.END)
        chatDisplay.config(state='disabled')

    sendButton = tk.Button(chatPage,text="Ask Gemini",command=sendPrompt)
    styleButton(sendButton, primary=True)
    sendButton.pack(pady=5)

    #pressing enter also is considered as sendButton/sends prompt
    promptEntry.bind('<Return>',sendPrompt)
    loadHistory()
    def goBack():
        chatPage.destroy()
        root.title('Main Menu')
        root.geometry('500x600')
        mainMenu.pack(fill="both", expand=True)

    backButton = tk.Button(chatPage, text="← Back", command=goBack)
    styleButton(backButton)
    backButton.pack(pady=10)
# endregion

def sendEmail(senderEmail, recipientEmail, subject, message, emailPage, mainMenu,isReply = False):
    data = f'Send|#|,|{senderEmail}|#|,|{recipientEmail}|#|,|{subject}|#|,|{message}'  #combine recepient email, subject and data with custom delimeter 
    if senderEmail==recipientEmail:
        messagebox.showerror("Error","Got No firends? Sorry cant email yourself!")
        return 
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
            mainMenu.pack(fill="both", expand=True)
        else:
            messagebox.showerror("Email Delivery FAILED!", response)    #this will keep the email page open so user can try again or edit the email and send it again

    except:
        messagebox.showerror("Email Delivery FAILED!", 'EMAIL COULDNT Be DELIVERED DUE To \n SOME ERROR!!!')
        emailPage.destroy()
        mainMenu.pack(fill="both", expand=True)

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

def registerUser(email,password,registerPage,mainMenu):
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
            mainMenu.pack(fill="both", expand=True)
        else:
            messagebox.showerror("Registration Failed",response)
    except:
        messagebox.showerror("Error","Could Not Connect to Server!")


def viewEmails(mainMenu, user_email):
    mainMenu.pack_forget()

    viewMessagesPage = tk.Frame(root, bg=FRAME_COLOR)
    viewMessagesPage.pack(fill="both", expand=True)

    heading = tk.Label(viewMessagesPage,text="Your Emails",font=("Arial", 20, "bold"),bg=FRAME_COLOR,fg=TEXT_COLOR)
    heading.pack(pady=15)
    root.title("View Emails")
    root.geometry("800x700")
    # viewMessagesPage.title("View Email")
    # viewMessagesPage.geometry('800x700')

    def showReceived():
        receivedEmailsButton.config(bg=BUTTON_COLOR,fg=TEXT_COLOR,disabledforeground=TEXT_COLOR,state='disabled')
        sentEmailsButton.config(bg=SECONDARY_COLOR,fg=TEXT_COLOR,state='normal')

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

                    messagesDisplay.insert(tk.END, "From: ", "heading")
                    messagesDisplay.insert(tk.END, f"{otherPerson}   |   ")

                    messagesDisplay.insert(tk.END, "Time: ", "heading")
                    messagesDisplay.insert(tk.END, f"{sent_time}\n")

                    messagesDisplay.insert(tk.END, "\tSubject: ", "heading")
                    messagesDisplay.insert(tk.END, f"{subject}\n")

                    messagesDisplay.insert(tk.END, "Message: ", "heading")
                    messagesDisplay.insert(tk.END, f"{message}\n")

                    replyButton = tk.Button(
                        messagesDisplay,
                        text="↩ Reply",
                        bg="#2E86C1", fg="white", font=('Arial', 9, 'bold'),cursor="hand2",
                        command=lambda sender=otherPerson: emailInterface(viewMessagesPage, user_email, prefillRecepientEmail=sender)
                    )
                    messagesDisplay.window_create(tk.END, window=replyButton)
                    messagesDisplay.insert(tk.END, '\n' + '-'*80 + '\n\n')

        except:
            messagesDisplay.insert(tk.END, "Error fetching received emails from the server.")

        messagesDisplay.config(state='disabled')
    
    def showSent():
        sentEmailsButton.config(bg=BUTTON_COLOR,fg=TEXT_COLOR,disabledforeground=TEXT_COLOR,state='disabled')
        receivedEmailsButton.config(bg=SECONDARY_COLOR,fg=TEXT_COLOR,state='normal')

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

                    messagesDisplay.insert(tk.END, "From: ", "heading")
                    messagesDisplay.insert(tk.END, f"{otherPerson}   |   ")

                    messagesDisplay.insert(tk.END, "Time: ", "heading")
                    messagesDisplay.insert(tk.END, f"{sent_time}\n")

                    messagesDisplay.insert(tk.END, "\tSubject: ", "heading")
                    messagesDisplay.insert(tk.END, f"{subject}\n")

                    messagesDisplay.insert(tk.END, "Message: ", "heading")
                    messagesDisplay.insert(tk.END, f"{message}\n")
                    messagesDisplay.insert(tk.END, ("-" * 79) + "\n\n")
        except:
            messagesDisplay.insert(tk.END, "Error fetching sent emails from the server.")

        messagesDisplay.config(state='disabled')

    def backButton():
        viewMessagesPage.destroy()
        root.title("Main Menu")
        root.geometry("500x600")
        mainMenu.pack(fill="both", expand=True)

    receivedEmailsButton = tk.Button(viewMessagesPage,text="Received Emails",width=20,command=showReceived)   
    styleButton(receivedEmailsButton,primary=True)
    receivedEmailsButton.pack(pady=5)

    sentEmailsButton = tk.Button(viewMessagesPage,text="Sent Emails",width=20,command=showSent)
    styleButton(sentEmailsButton)
    sentEmailsButton.pack(pady=5)

    emailTypesLabel = tk.Label(viewMessagesPage,text="Emails Types:",font=("Arial", 12, "bold"),bg=FRAME_COLOR,fg=TEXT_COLOR)
    emailTypesLabel.pack(anchor="w", padx=25, pady=10)

    #Text box to show emails
    messagesDisplay = tk.Text(viewMessagesPage,width=90,height=20,state="disabled",bg=ENTRY_COLOR,
                              fg=TEXT_COLOR,insertbackground=TEXT_COLOR,relief="flat",bd=0,padx=10,pady=10,
                              selectbackground=BUTTON_COLOR)
    messagesDisplay.pack(fill="both", expand=True, padx=20, pady=5)

    messagesDisplay.tag_configure("heading",foreground=HEADING_COLOR,font=("Arial", 10, "bold"))
    
    # backButton = tk.Button(viewMessagesPage, text = 'Back', command = backButton, padx = 15, pady = 5)
    backButton = tk.Button(viewMessagesPage,text='← Back',command=backButton)
    styleButton(backButton)
    backButton.pack(pady=10)

    showReceived()  # Show received emails by default when the page opens

def exit_app():
    root.destroy()

# region GUI (SIMPLE)

root = tk.Tk()
root.title("Email and Chatbot Application")
root.geometry("500x600")
root.configure(bg=BG_COLOR)
loginInterface()
root.mainloop()
clientSocket.close()
chatSocket.close()
# endregion