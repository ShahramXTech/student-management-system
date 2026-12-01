# Student Management System

A Flask web app and JSON API to create, list, update and delete student records,
with grade calculation, unit tests, CI and a concurrent processing endpoint.

## Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

## Run
python app.py
Open http://127.0.0.1:5000 in the browser.

## API
GET /students | POST /students | PUT /students/<id> | DELETE /students/<id>
GET /process?mode=sequential|threaded|async

## Run tests
python -m unittest discover -s tests -t . -v
