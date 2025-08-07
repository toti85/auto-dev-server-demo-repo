from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        'message': '🎯 AUTO-DEV-SERVER FLASK DEMO!',
        'framework': 'Flask',
        'detectedBy': 'auto-dev-server module',
        'status': 'Professional demo completed',
        'author': 'Toti85',
        'port': 5000,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print('🚀 Flask demo server starting...')
    print('✅ Auto-detected and started by auto-dev-server module!')
    app.run(host='0.0.0.0', port=5000, debug=True)
