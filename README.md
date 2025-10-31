Website is Live here ➡️ https://mylinkapp.vercel.app/

🔗 URL Shortener Service (Flask/Python)

This is a minimalist, high-performance web service built to accept a long URL and generate a unique, short corresponding link (e.g., http://example.com/xyz).

Key Features:

RESTful API: Implements two main endpoints: shortening (POST /) and redirection (GET /<short\_id>).

Unique ID Generation: Uses the Hashids algorithm to create short, non-sequential identifiers.

Optimized Redirection: Uses an indexed SQLite database for near-instantaneous mapping lookup.

Tech Stack: Python (Flask), SQLite, HTML/CSS.

Installation and Setup:

Prerequisites: Python 3.x

1. Clone & Install Dependencies: git clone https://github.com/jiteshkadam/url-shortener-flask.git then pip install Flask hashids.

2. Initialize Database: python init_db.py to create the database.db file and the urls table.

3. Run Application: Start the Flask server with python app.py. Open your browser to the address shown (typically http://127.0.0.1:5000/).
