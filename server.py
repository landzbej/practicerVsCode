from flask import Flask

app = Flask(__name__)

@app.route('/hello')
def hello():
    return 'Hello, API, Hello! This is my new branch with changes'

if __name__ == '__main__':
    app.run(debug=True)
