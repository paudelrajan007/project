💬 Python Chat App (LAN)
A local area network chat application built with Python's socket programming and Tkinter for the GUI.

Features
Real-time messaging over LAN

Multiple client support with threading

User nickname system

Command support (/exit, /nick, /mute, /unmute, /users)

Chat logging with timestamps

Simple GUI interface

Installation
Ensure you have Python installed

No additional dependencies needed (uses built-in libraries)

Usage
Starting the Server
Run the server on one computer:

bash
python chat_server.py
Note the server's IP address (use ipconfig on Windows or ifconfig on Mac/Linux)

Connecting Clients
Run the client on each computer:

bash
python chat_client.py
Enter the server's IP address when prompted

Choose a nickname

Start chatting!

Available Commands
/exit - Leave the chat

/nick [new_name] - Change your nickname

/mute [user] - Mute a user

/unmute [user] - Unmute a user

/users - List online users

Testing with Two Users
Start the server on one computer

Run a client on the same computer (use localhost as IP)

Run another client on a different computer (use server's LAN IP)

Send messages between both clients to test functionality

Chat Logs
All messages are saved to chat_log.txt on the server with timestamps.

File Structure
text
.
├── weather_app.py # Real-Time Weather App
├── chat_server.py # Chat Application Server
├── chat_client.py # Chat Application Client
├── chat_log.txt # Chat logs (created automatically)
└── README.md # This file
Requirements
Weather App
Python 3.6+

streamlit

requests

pytz

Chat App
Python 3.6+

No external dependencies

Notes
The Weather App requires an internet connection to fetch data from OpenWeatherMap

The Chat App works on local networks without internet access

For the Chat App, ensure firewalls allow connections on the specified port (default: 12345)

License
These projects are open source and available under the MIT License.
