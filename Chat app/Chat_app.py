import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, simpledialog

class ChatClient:
    def __init__(self):
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.nickname = None
        self.connected = False
        
        # Create GUI
        self.root = tk.Tk()
        self.root.title("LAN Chat App")
        self.root.geometry("600x500")
        
        # Chat display
        self.chat_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, state='disabled')
        self.chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Message input
        input_frame = tk.Frame(self.root)
        input_frame.pack(padx=10, pady=10, fill=tk.X)
        
        self.msg_entry = tk.Entry(input_frame)
        self.msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.msg_entry.bind("<Return>", self.send_message)
        
        self.send_btn = tk.Button(input_frame, text="Send", command=self.send_message)
        self.send_btn.pack(side=tk.RIGHT, padx=(5, 0))
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Disconnected")
        status_bar = tk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def connect_to_server(self):
        """Connect to the chat server"""
        # Get server details
        host = simpledialog.askstring("Server", "Enter server IP:", initialvalue="localhost")
        if not host:
            return False
            
        port = simpledialog.askinteger("Server", "Enter server port:", initialvalue=12345)
        if not port:
            return False
            
        # Get nickname
        self.nickname = simpledialog.askstring("Nickname", "Choose a nickname:")
        if not self.nickname:
            return False
            
        try:
            # Connect to server
            self.client_socket.connect((host, port))
            self.connected = True
            
            # Send nickname
            self.client_socket.send(self.nickname.encode('utf-8'))
            
            # Start receiving thread
            receive_thread = threading.Thread(target=self.receive_messages)
            receive_thread.daemon = True
            receive_thread.start()
            
            self.status_var.set(f"Connected to {host}:{port} as {self.nickname}")
            return True
            
        except Exception as e:
            self.display_message(f"Connection error: {e}")
            return False
    
    def receive_messages(self):
        """Receive messages from server"""
        while self.connected:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if message:
                    self.display_message(message)
                else:
                    # Server closed connection
                    self.display_message("Disconnected from server")
                    self.connected = False
                    self.status_var.set("Disconnected")
                    break
            except:
                self.display_message("Disconnected from server")
                self.connected = False
                self.status_var.set("Disconnected")
                break
    
    def send_message(self, event=None):
        """Send message to server"""
        if not self.connected:
            self.display_message("Not connected to server")
            return
            
        message = self.msg_entry.get()
        if message:
            try:
                self.client_socket.send(message.encode('utf-8'))
                # If exit command, disconnect
                if message == '/exit':
                    self.connected = False
                    self.status_var.set("Disconnected")
                self.msg_entry.delete(0, tk.END)
            except:
                self.display_message("Failed to send message")
                self.connected = False
                self.status_var.set("Disconnected")
    
    def display_message(self, message):
        """Display message in chat area"""
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, message + '\n')
        self.chat_area.config(state='disabled')
        self.chat_area.yview(tk.END)  # Auto-scroll to bottom
    
    def run(self):
        """Start the client application"""
        if self.connect_to_server():
            self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
            self.root.mainloop()
        else:
            self.root.destroy()
    
    def on_closing(self):
        """Handle window closing"""
        if self.connected:
            try:
                self.client_socket.send("/exit".encode('utf-8'))
            except:
                pass
        self.root.destroy()

if __name__ == "__main__":
    client = ChatClient()
    client.run()