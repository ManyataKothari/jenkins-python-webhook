from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Name: Manyata Kothari <br> AppID: 12345"

if __name__ == '__main__':
    app.run(port=8081)
