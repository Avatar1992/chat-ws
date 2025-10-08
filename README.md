# Built and Deployed a Real-Time Chat Application on AWS using Flask, Docker..

# local

(python3 -m venv venv; source venv/bin/activate)


(pip install -r requirements.txt)


(python3 server.py  # test UI at http://127.0.0.1:5000 and /health)


(docker build -t chat-ws:local .)


(docker run -p 5000:5000 chat-ws:local)
