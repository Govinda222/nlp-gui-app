from tkinter import *
from tkinter import messagebox
from mydb import Database
from myapi import API


class NLPApp:
    def __init__(self):
        self.dbo = Database()
        self.apio = API()

        self.root = Tk()
        self.root.title("NLPApp")
        self.root.geometry("350x620")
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

        login_button = Button(
            self.root, text="Login", width=30, height=2, command=self.perform_login
        )
        login_button.pack(pady=(10, 10))

        label3 = Label(self.root, text="Not a member?", bg="#34495E", fg="white")
        label3.pack(pady=(20, 10))

        register_button = Button(
            self.root, text="Register Now", width=15, command=self.register_gui
        )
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

        register_button = Button(
            self.root, text="Register", width=30, height=2, command=self.perform_registration
        )
        register_button.pack(pady=(10, 10))

        label3 = Label(self.root, text="Already a member?", bg="#34495E", fg="white")
        label3.pack(pady=(20, 10))

        login_button = Button(
            self.root, text="Login Now", width=15, command=self.login_gui
        )
        login_button.pack(pady=(10, 10))

    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()

    def perform_registration(self):
        name = self.name_input.get().strip()
        email = self.email_input.get().strip()
        password = self.password_input.get().strip()

        if not name or not email or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        response = self.dbo.add_data(name, email, password)
        if response:
            messagebox.showinfo("Success", "Registration successful, please login")
            self.login_gui()
        else:
            messagebox.showerror("Error", "Account already exists")

    def perform_login(self):
        email = self.email_input.get().strip()
        password = self.password_input.get().strip()

        response = self.dbo.search(email, password)
        if response:
            messagebox.showinfo("Success", "Welcome")
            self.home_gui()
        else:
            messagebox.showerror("Error", "Please check the email or password")

    def home_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg="#34495E", fg="white")
        heading.pack(pady=(30, 30))
        heading.configure(font=("verdana", 24, "bold"))

        sentiment_button = Button(
            self.root, text="Sentiment Analysis", width=30, height=4, command=self.sentiment_gui
        )
        sentiment_button.pack(pady=(10, 10))

        ner_button = Button(
            self.root, text="Named Entity Recognition", width=30, height=4, command=self.ner_gui
        )
        ner_button.pack(pady=(10, 10))

        emotion_button = Button(
            self.root, text="Emotion Analysis", width=30, height=4, command=self.emotion_gui
        )
        emotion_button.pack(pady=(10, 10))

        logout_button = Button(self.root, text="Logout", width=15, command=self.login_gui)
        logout_button.pack(pady=(20, 10))

    # --- SENTIMENT ANALYSIS ---
    def sentiment_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg="#34495E", fg="white")
        heading.pack(pady=(20, 10))
        heading.configure(font=("verdana", 24, "bold"))

        heading2 = Label(self.root, text="Sentiment Analysis", bg="#34495E", fg="white")
        heading2.pack(pady=(5, 20))
        heading2.configure(font=("verdana", 18))

        label1 = Label(self.root, text="Enter the text", bg="#34495E", fg="white")
        label1.pack(pady=(5, 5))
        self.sentiment_input = Entry(self.root, width=40)
        self.sentiment_input.pack(pady=(5, 10), ipady=5)

        sentiment_button = Button(
            self.root, text="Analyze Sentiment", width=18, command=self.do_sentiment_analysis
        )
        sentiment_button.pack(pady=(10, 10))

        self.sentiment_result = Label(
            self.root, text="", bg="#34495E", fg="white", wraplength=280, justify="left"
        )
        self.sentiment_result.pack(pady=(15, 15))
        self.sentiment_result.configure(font=("verdana", 11))

        goback_button = Button(self.root, text="Go Back", width=15, command=self.home_gui)
        goback_button.pack(pady=(10, 10))

    def do_sentiment_analysis(self):
        text = self.sentiment_input.get().strip()
        if not text:
            messagebox.showerror("Error", "Please enter some text")
            return
        self.sentiment_result["text"] = "Analyzing..."
        self.root.update()
        try:
            result = self.apio.sentiment_analysis(text)
            self.sentiment_result["text"] = result
        except Exception as e:
            messagebox.showerror("API Error", str(e))
            self.sentiment_result["text"] = ""

    # --- NAMED ENTITY RECOGNITION ---
    def ner_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg="#34495E", fg="white")
        heading.pack(pady=(20, 10))
        heading.configure(font=("verdana", 24, "bold"))

        heading2 = Label(self.root, text="Named Entity Recognition", bg="#34495E", fg="white")
        heading2.pack(pady=(5, 20))
        heading2.configure(font=("verdana", 16))

        label1 = Label(self.root, text="Enter the text", bg="#34495E", fg="white")
        label1.pack(pady=(5, 5))
        self.ner_input = Entry(self.root, width=40)
        self.ner_input.pack(pady=(5, 10), ipady=5)

        ner_button = Button(
            self.root, text="Analyze Entities", width=18, command=self.do_ner
        )
        ner_button.pack(pady=(10, 10))

        self.ner_result = Label(
            self.root, text="", bg="#34495E", fg="white", wraplength=280, justify="left"
        )
        self.ner_result.pack(pady=(15, 15))
        self.ner_result.configure(font=("verdana", 11))

        goback_button = Button(self.root, text="Go Back", width=15, command=self.home_gui)
        goback_button.pack(pady=(10, 10))

    def do_ner(self):
        text = self.ner_input.get().strip()
        if not text:
            messagebox.showerror("Error", "Please enter some text")
            return
        self.ner_result["text"] = "Extracting entities..."
        self.root.update()
        try:
            result = self.apio.ner(text)
            self.ner_result["text"] = result
        except Exception as e:
            messagebox.showerror("API Error", str(e))
            self.ner_result["text"] = ""

    # --- EMOTION ANALYSIS ---
    def emotion_gui(self):
        self.clear()

        heading = Label(self.root, text="NLPApp", bg="#34495E", fg="white")
        heading.pack(pady=(20, 10))
        heading.configure(font=("verdana", 24, "bold"))

        heading2 = Label(self.root, text="Emotion Analysis", bg="#34495E", fg="white")
        heading2.pack(pady=(5, 20))
        heading2.configure(font=("verdana", 18))

        label1 = Label(self.root, text="Enter the text", bg="#34495E", fg="white")
        label1.pack(pady=(5, 5))
        self.emotion_input = Entry(self.root, width=40)
        self.emotion_input.pack(pady=(5, 10), ipady=5)

        emotion_button = Button(
            self.root, text="Analyze Emotion", width=18, command=self.do_emotion_analysis
        )
        emotion_button.pack(pady=(10, 10))

        self.emotion_result = Label(
            self.root, text="", bg="#34495E", fg="white", wraplength=280, justify="left"
        )
        self.emotion_result.pack(pady=(15, 15))
        self.emotion_result.configure(font=("verdana", 11))

        goback_button = Button(self.root, text="Go Back", width=15, command=self.home_gui)
        goback_button.pack(pady=(10, 10))

    def do_emotion_analysis(self):
        text = self.emotion_input.get().strip()
        if not text:
            messagebox.showerror("Error", "Please enter some text")
            return
        self.emotion_result["text"] = "Detecting emotion..."
        self.root.update()
        try:
            result = self.apio.emotion_prediction(text)
            self.emotion_result["text"] = result
        except Exception as e:
            messagebox.showerror("API Error", str(e))
            self.emotion_result["text"] = ""


nlp = NLPApp()