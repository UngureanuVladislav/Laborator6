import os
import mysql.connector
import logging
from flask import Flask, request, render_template_string, redirect

app = Flask(__name__)

# Configurare loguri
log_dir = "/app/logs"
os.makedirs(log_dir, exist_ok=True)
logging.basicConfig(filename=os.path.join(log_dir, 'app.log'), level=logging.INFO, 
                    format='%(asctime)s - %(message)s')

def get_db_connection():
    conn = mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'db'),
        database=os.environ.get('DB_NAME', 'Myapp_base'),
        user=os.environ.get('DB_USER', 'user'),
        password=os.environ.get('DB_PASSWORD', 'password')
    )
    return conn

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Laborator 6 12test</title></head>
<body>
    <h2>Adaugă un mesaj:</h2>
    <form method="POST" action="/">
        <input type="text" name="message" required>
        <button type="submit">Trimite</button>
    </form>
    <h2>Mesaje:</h2>
<ul>
    {% for msg in messages %}
        <li>{{ msg[1] }}</li>
    {% endfor %}
</ul>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = get_db_connection()
    cur = conn.cursor()

    if request.method == 'POST':
        message = request.form['message']
        cur.execute('INSERT INTO messages (content) VALUES (%s)', (message,))
        conn.commit()
        logging.info(f'Mesaj nou adăugat: {message}')
        cur.close()
        conn.close()
        return redirect('/')

    cur.execute('SELECT * FROM messages;')
    messages = cur.fetchall()
    cur.close()
    conn.close()
    
    logging.info('Pagina a fost accesată.')
    return render_template_string(HTML_TEMPLATE, messages=messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
