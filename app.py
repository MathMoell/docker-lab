from flask import Flask
import datetime
import socket

app = Flask(__name__)

@app.route('/')
def home():
    return f"""
    <h1>Docker Labor – Flask</h1>
    <p>Tudeng: <strong>[SINU NIMI]</strong></p>
    <p>Kuupäev: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
    <p>Container ID: {socket.gethostname()}</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
