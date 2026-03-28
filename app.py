from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def home():
    return send_from_directory('templates', 'index.html')

@app.route('/<page>')
def serve_page(page):
    # Премахни .html ако потребителят го е добавил
    page = page.replace('.html', '')
    
    # Създай името на файла
    filename = page + '.html'
    
    # Провери дали файла съществува в templates
    filepath = os.path.join('templates', filename)
    
    if os.path.exists(filepath):
        return send_from_directory('templates', filename)
    else:
        return f"Page '{filename}' not found", 404

if __name__ == '__main__':
    # Production config - uses PORT from environment (Render sets this)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
