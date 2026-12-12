from socket import *
import tkinter as tk
from tkinter import messagebox

# region SERVER INITIALIZATION

serverName='localhost'
serverPort=10010

clientSocket=socket(AF_INET,SOCK_STREAM)
clientSocket.connect((serverName,serverPort))

# endregion

# region Interfaces

def emailInterface():
    emailPage = tk.Toplevel(root)
    emailPage.title("Compose Email")
    emailPage.geometry('600x600')

    # RECEIPEINT EMAIL ENTRY
    tk.Label(emailPage, text = "Recepient Email: ", font = ('Arial',15,'bold')).pack(pady = 5)
    recepientEmailField = tk.Entry(emailPage, width = 35)
    # recepientEmailField.insert(0,"Enter Recepient Email (example: moiz@gmail.com)")
    recepientEmailField.pack()
    # recepientEmail = recepientEmailField.get()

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

    # Send Button
    sendButton = tk.Button(
        emailPage, text = 'Send Email!',state = 'disabled', command = lambda: sendEmail(recepientEmailField.get(),emailSubjectField.get().strip() or "(No Subject)",messageInput.get("1.0", tk.END).strip(), emailPage)
    )
    sendButton.pack(pady = 15)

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

def sendEmail(recipientEmail, subject, message,emailPage):
    data = f'{recipientEmail} |#|,| {subject} |#|,| {message}'  #combine recepient email, subject and data with custom delimeter 
    try:

        clientSocket.send(data.encode())                            #SEND data TO THE SERVER
        messagebox.showinfo("Email Delivery Success", "EMAIL SUCCESSFULLY DELIVERED!")
        emailPage.destroy()

    except:
        messagebox.showerror("Email Delivery FAILED!", 'EMAIL COULDNT Be DELIVERED DUE To \n SOME ERROR!!!')
        emailPage.destroy()

    
def view_messages():
    viewMessagesPage = tk.Toplevel(root)
    viewMessagesPage.title("View Email")
    viewMessagesPage.geometry('800x700')

    tk.Label(viewMessagesPage, text="Your Emails", font=('Arial', 15, 'bold')).pack(pady=10)

    def showReceived():
        receivedEmailsButton.config(bg='lightblue', state ='disabled')
        sentEmailsButton.config(bg='SystemButtonFace', state ='normal')

        messagesDisplay.config(state='normal')
        messagesDisplay.delete('1.0', tk.END)
        emailTypesLabel.config(text = "Emails Types: Received Emails")
        
        #messagesDisplay.insert(tk.END, "____REVEIVED EMAILS_____\n\n")
        # (Later::::: FETCH RECEIVED EMALS FROM SERVER AND DISPLAY THEM HERE)
        messagesDisplay.config(state='disabled')
    
    def showSent():
        sentEmailsButton.config(bg = 'lightblue', state ='disabled')
        receivedEmailsButton.config(bg = 'SystemButtonFace', state ='normal')

        messagesDisplay.config(state='normal')
        messagesDisplay.delete('1.0', tk.END)
        emailTypesLabel.config(text = "Emails Types: Sent Emails")
        #messagesDisplay.insert(tk.END, "____SENT EMAILS_____\n\n")
        # (Later::::: FETCH SENT EMALS FROM SERVER AND DISPLAY THEM HERE)
        messagesDisplay.config(state='disabled')

    def backButton():
        viewMessagesPage.destroy()

    receivedEmailsButton = tk.Button(viewMessagesPage, text = 'Received Emails', width = 20, command = showReceived)
    receivedEmailsButton.pack(pady = 5)

    sentEmailsButton = tk.Button(viewMessagesPage, text = 'Sent Emails', width = 20, command = showSent)
    sentEmailsButton.pack(pady = 5)

    emailTypesLabel = tk.Label(viewMessagesPage, text = "Emails Types: ", font = ('Arial', 12, 'bold'))
    emailTypesLabel.pack(anchor = 'w', padx =(40,0), pady = (0,0))

    #Text box to show emaisl
    messagesDisplay = tk.Text(viewMessagesPage, width = 80, height = 30, state = 'disabled')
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
root.title("My Email Application")
root.geometry("500x600")

heading = tk.Label(root, text="WELCOME!", font=("Arial", 18))
heading.pack(pady=20)

sendEmailButton = tk.Button(root, text="1. Send Email", command=emailInterface)
sendEmailButton.pack(pady=5)

viewMessageButton = tk.Button(root, text="2. View Messages", command=view_messages)
viewMessageButton.pack(pady=5)

exitButton = tk.Button(root, text="3. Exit", command=exit_app)
exitButton.pack(pady=5)

root.mainloop()

# endregion



