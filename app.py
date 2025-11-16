from flask import Flask, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

LARAVEL_API_URL = "http://localhost:8000"

#Flask receives the request from frontend.
#Flask forwards the request to Laravel (http://127.0.0.1:8000/api/dishes).
#Flask gets the JSON data from Laravel.
#Flask sends that JSON back to the frontend.

@app.route('/dishes', methods=['GET'])
def getDishes():
  try:
    response = requests.get(f"{LARAVEL_API_URL}/api/dishes") #2 When frontend calls http://127.0.0.1:5000/dishes, Flask runs this code:
    response.raise_for_status() #will throw an error if Laravel returns a bad response (like 404 or 500).
    dishes = response.json() #converts the Laravel API response into Python data (like a list or dictionary).
    return jsonify(dishes) #sends it back to frontend
  except requests.exceptions.RequestException as e:
    return jsonify({"error: ": str(e)}),500


@app.route('/categories', methods=['GET'])
def getCategories():
  try:
    response = requests.get(f"{LARAVEL_API_URL}/api/categories")
    response.raise_for_status()
    categories = response.json()
    return jsonify(categories)
  except requests.exceptions.RequestException as e:
    return jsonify({"error: ": str(e)}),500


if __name__ == '__main__':
  app.run(debug=True, port=5000)
