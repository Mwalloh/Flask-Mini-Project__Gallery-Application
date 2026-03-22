import requests
from flask import Flask, render_template
from keys.secret_keys import access_key

app = Flask(__name__)

""" Logic for fetching data """
def get_photos(category):
    url = "https://api.unsplash.com/search/photos"
    
    params = {
        'query': category,
        'per_page': 10,
        'client_id': access_key
    }
    
    response = requests.get(url, params=params)
    if response.status_code != 200:
        return []
    
    data = response.json()
    return data.get('results', [])


""" Flask App """
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/category/<name>')
def category(name):
    photos = get_photos(name)
    return render_template('gallery.html', photos=photos, category=name)

if __name__ == "__main__":
    app.run(port=5555, debug=True)