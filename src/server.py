import sys, socket

class ChatClient:
	IP_ADDR		: str = "127.0.0.1"
	ADDR_PORT	: int = 420
	Listening	: bool = False
	Channels	: list[str] = []
	online_users: list[str] = []
	def __init__(self, ip: str, port: int):
		if ip != "" and ip != None:
			self.IP_ADDR = ip

		if port != 420 and port != None:
			self.ADDR_PORT = port

		self.Server = socket.socket(socket.AF_INET, socket.SOCK_STREAM, 0)
		self.Server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
		if sys.platform != "win32":
			self.Server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)

	def Login(self, username: str, password: str):
		self.Server.connect((self.IP_ADDR, self.ADDR_PORT))
		self.Server.send(f"client_name:{username}:{password}".encode())

		r = self.Server.recv(1024).decode().strip()
		if r == "X": return False

		users = self.Server.recv(1024).decode().strip()
		self.online_users = users.split(",")
		if r == f"Hello: {self.Username}":
			return True

		return False

	def Listener(self, msg_handler, user_online_handler, user_offline_handler):
		self.MsgHandler = msg_handler
		self.UserOnlineHandler = user_online_handler
		self.UserOfflineHandler = user_offline_handler

		self.Listening = True
		while self.Listening != False:
			try: data = self.Server.recv(1024)
			except: break

			data = data.decode().strip()
			args = data.split(":")
			if data.startswith("#") and self.is_channel_valid(args[0]):
				self.MsgHandler(data, args)
			
			if "has entered the channel" in data:
				self.online_users.append(args[1])
				self.UserOnlineHandler(data, args)
				
			if "has left the channel" in data:
				self.online_users.remove(args[1])
				self.UserOfflineHandler(data, args)

	def is_channel_valid(self, chan):
		return (chan in self.Channels)
