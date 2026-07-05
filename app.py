"""Minimal Flask application exposing a single hello route.

This module provides a small Flask app used for development and
demonstration purposes. Run this file directly to start a local
development server on port 5000.
"""

from typing import Final
from flask import Flask


# The Flask application instance used by the module.
app: Final[Flask] = Flask(__name__)


@app.route('/')
def index() -> str:
    """Handle requests to the root path and return a greeting.

    Returns:
        A simple plain-text greeting for the root route.
    """

    return 'Hello, Flask!'


if __name__ == '__main__':
    # Start the development server. Do not enable `debug` in production.
    # To enable the interactive debugger during development, set the
    # environment variable `FLASK_DEBUG=1` or run via the Flask CLI.
    app.run(host='0.0.0.0', port=5000, debug=False)
