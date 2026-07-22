import threading

import tkinter as tk

from .server import *
class App:
	GUI			: tk = None
	LoginGUI 	: tk = None
	Controls	: list = None
	ListBox		: list = None
	Conn		: ChatClient
	def __init__(self):
		self.Conn = ChatClient(None, None)
		self.Login()
		self.GUI = tk.Tk()
		self.GUI.configure(bg="black")
		self.GUI.title("Chat")
		self.GUI.geometry("500x500")

	def Login(self):
		"""
			TODO; Create a new login form
		"""
		self.LoginGUI = tk.Tk()
		self.LoginGUI.configure(bg="black")
		self.LoginGUI.title("Login")
		self.LoginGUI.geometry("300x200")
		self.LoginGUI.mainloop()

		threading.Thread(target=self.Conn.Listener, args=(None,None,None)).start()

	def HandleLoginInput(self):
		username = self.Controls[0].get()
		password = self.Controls[1].get()

		if self.Conn.Login(username, password):
			self.LoginGUI.destroy()
		else:
			print("Login Failed")

	def setup_message_list(self, handler):
		self.Welcome_msg = tk.Label(self.GUI,
			text = "Welcome: root!",
			bg = "black", fg = "white"
		)
		self.Welcome_msg.place(x = 30, y = 8)

		self.ListBox = tk.Listbox(self.GUI,
			height=200, width=200,
			bg = "black", fg = "white"
		)
		self.ListBox.place(x = 10, y = 35, width = 480, height = 425)
		self.ListBox.bind("<<ListboxSelect>>", handler)

		self.TextBox = tk.Entry(self.GUI, bg = "black", fg = "white")
		self.TextBox.place(x = 10, y = 465, width = 480, height = 30)
		self.TextBox.bind("<Return>", self.send_msg)

	def send_msg(self, event):
		msg: str = self.TextBox.get()
		self.ListBox.insert(tk.END, msg)
		self.TextBox.delete(0, tk.END)

	def on_select(self, event):
		selection = self.ListBox.curselection()
		if selection:
			index = selection[0]
			value = self.ListBox.get(index)
			print("Selected:", value)

	def display(self):
		self.GUI.mainloop()
