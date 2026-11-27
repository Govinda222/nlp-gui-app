from tkinter import *


class NLPApp:
    def __init__(self):
        self.root = Tk()
        self.root.title("NLPApp")
        self.root.geometry("300x600")
        self.root.iconbitmap("resources/favicon.ico")
        self.root.configure(background="#34495E")
        self.login_gui()
        self.root.mainloop()

    def login_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg="#34495E", fg="white")
        heading.pack(pady=(30, 30))
        heading.configure(font=("verdana", 24, "bold"))

        label1 = Label(self.root, text="Enter Email", bg="#34495E", fg="white")
        label1.pack(pady=(10, 10))
        self.email_input = Entry(self.root, width=40)
        self.email_input.pack(pady=(5, 10), ipady=5)

        label2 = Label(self.root, text="Enter Password", bg="#34495E", fg="white")
        label2.pack(pady=(10, 10))
        self.password_input = Entry(self.root, width=40, show="*")
        self.password_input.pack(pady=(5, 10), ipady=5)

        login_button = Button(self.root, text="Login", width=30, height=2)
        login_button.pack(pady=(10, 10))

        label3 = Label(self.root, text="Not a member?", bg="#34495E", fg="white")
        label3.pack(pady=(20, 10))

        register_button = Button(self.root, text="Register Now", width=15, command=self.register_gui)
        register_button.pack(pady=(10, 10))

    def register_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg="#34495E", fg="white")
        heading.pack(pady=(30, 30))
        heading.configure(font=("verdana", 24, "bold"))

        label0 = Label(self.root, text="Enter Name", bg="#34495E", fg="white")
        label0.pack(pady=(10, 10))
        self.name_input = Entry(self.root, width=40)
        self.name_input.pack(pady=(5, 10), ipady=5)

        label1 = Label(self.root, text="Enter Email", bg="#34495E", fg="white")
        label1.pack(pady=(10, 10))
        self.email_input = Entry(self.root, width=40)
        self.email_input.pack(pady=(5, 10), ipady=5)

        label2 = Label(self.root, text="Enter Password", bg="#34495E", fg="white")
        label2.pack(pady=(10, 10))
        self.password_input = Entry(self.root, width=40, show="*")
        self.password_input.pack(pady=(5, 10), ipady=5)

        register_button = Button(self.root, text="Register", width=30, height=2)
        register_button.pack(pady=(10, 10))

        label3 = Label(self.root, text="Already a member?", bg="#34495E", fg="white")
        label3.pack(pady=(20, 10))

        login_button = Button(self.root, text="Login Now", width=15, command=self.login_gui)
        login_button.pack(pady=(10, 10))

    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()


nlp = NLPApp()