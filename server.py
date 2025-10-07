from flask import Flask, render_template
from flask_socketio import SocketIO, send
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY','change-me')
REDIS_URL = os.getenv('REDIS_URL')  # e.g. redis://redis-endpoint:6379/0

# Use Redis message queue if REDIS_URL set (scales across instances)
socketio = SocketIO(app, cors_allowed_origins="*", message_queue=REDIS_URL)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    return 'ok', 200

@socketio.on('message')
def handle_message(msg):
    send(msg, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)

