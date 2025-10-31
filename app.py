import sqlite3
import re
import os
from hashids import Hashids
from flask import Flask, render_template, request, flash, redirect, url_for

# --- Configuration & Setup ---
app = Flask(__name__)
app.config['SECRET_KEY'] = 'a-super-secret-key-replace-this'
hashids = Hashids(min_length=6, salt=app.config['SECRET_KEY'])


def get_db_connection():
    # Use a temporary path on Vercel, or local path otherwise
    db_path = 'database.db'
    if os.environ.get('VERCEL'):
        db_path = '/tmp/database.db'

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    conn.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            original_url TEXT NOT NULL,
            short_id TEXT UNIQUE NOT NULL
        )
    ''')
    conn.commit()

    return conn


def is_valid_url(url):
    regex = re.compile(
        r'^(?:http|ftp)s?://'
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'
        r'localhost|'
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
        r'(?::\d+)?'
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return re.match(regex, url) is not None


# --- Routes (REST API Endpoints) ---

@app.route('/', methods=('GET', 'POST'))
def index():
    conn = get_db_connection()
    short_url = None

    if request.method == 'POST':
        original_url = request.form['url']

        if not is_valid_url(original_url):
            flash('Invalid URL provided. Please include http:// or https://', 'error')
        else:
            cursor = conn.execute('INSERT INTO urls (original_url, short_id) VALUES (?, ?)',
                                  (original_url, 'placeholder'))
            conn.commit()
            url_id = cursor.lastrowid

            short_id = hashids.encode(url_id)

            conn.execute('UPDATE urls SET short_id = ? WHERE id = ?', (short_id, url_id))
            conn.commit()

            short_url = request.host_url + short_id

    conn.close()
    return render_template('index.html', short_url=short_url)


@app.route('/<short_id>')
def redirect_to_url(short_id):
    conn = get_db_connection()
    url_data = conn.execute('SELECT original_url FROM urls WHERE short_id = ?',
                            (short_id,)).fetchone()
    conn.close()

    if url_data is not None:
        original_url = url_data['original_url']
        return redirect(original_url)
    else:
        flash(f'The short URL "{short_id}" does not exist.', 'error')
        return redirect(url_for('index'))


# --- Run the App ---
if __name__ == '__main__':
    app.run(debug=True)