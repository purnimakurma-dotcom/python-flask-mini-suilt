from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "Welcome to the Flask application!"

if __name__ == '__main__':
    app.run(debug=True)

