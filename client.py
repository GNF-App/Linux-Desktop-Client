from src.chat_gui import *
from src.server import *

try:
	a: App = App()
	a.setup_message_list(a.on_select)
	a.display()
except KeyboardInterrupt:
	exit(0)
except Exception as e:
	print(f"An error occurred: {e}")
	exit(0)