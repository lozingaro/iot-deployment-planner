#!/usr/bin/env bash
export FLASK_ENV=development
export FLASK_APP=src/runner.py
flask run -h 127.0.0.1 -p 3330