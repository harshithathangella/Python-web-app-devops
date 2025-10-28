from flask import Flask, send_from_directory, jsonify

app = Flask(__name__, static_folder='static')

@app.route('/')
def home():
    return send_from_directory('static', 'index.html')

@app.route('/about')
def about():
    return send_from_directory('static', 'about.html')

@app.route('/contact')
def contact():
    return send_from_directory('static', 'contact.html')

@app.route('/health')
def health():
    return jsonify(status="UP", message="Python Web App is healthy!")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
