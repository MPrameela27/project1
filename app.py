from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/health')
def health_check():
    return {'status': 'ok'}, 200

if __name__ == '__main__':
    print("This change was made in the feature branch")
    app.run(host='0.0.0.0', port=5000, debug=True)
