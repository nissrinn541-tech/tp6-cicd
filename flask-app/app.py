from flask import Flask
import socket
import math

app = Flask(__name__)

@app.route("/")
def index():
    return f"Bonjour depuis le conteneur {socket.gethostname()} !\n"

@app.route("/health")
def health():
    return "ok\n"

@app.route("/charge")
def charge():
    total = 0
    for i in range(1, 1000000):
        total += math.sqrt(i)
    return f"Charge CPU terminée : {total}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
