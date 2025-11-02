# from flask import Flask, render_template, request, redirect, url_for, flash, session
# from flask_sqlalchemy import SQLAlchemy
# #from werkzeug.security import generate_password_hash, check_password_hash
# from dotenv import load_dotenv
# from functools import wraps
# import requests
# import random
# import os
# from dotenv import load_dotenv
# from timezonefinder import TimezoneFinder
# from datetime import datetime, timedelta
# import pytz




# # load .env file (so NEWS_API_KEY is available)
# load_dotenv("News.env")
# NEWS_API_KEY = os.getenv("NEWS_API_KEY")
# print("News API Key:", NEWS_API_KEY) 

# def get_weather_news(query="weather", page_size=5):
#     """
#     Fetch recent weather-related news articles (returns a list of simplified dicts).
#     """
#     if not NEWS_API_KEY:
#         # no key configured — return empty list
#         print("NEWS_API_KEY not set. Skipping news fetch.")
#         return []

#     url = "https://newsapi.org/v2/everything"
#     params = {
#         "q": query,
#         "pageSize": page_size,
#         "sortBy": "publishedAt",
#         "language": "en",
#         "apiKey": NEWS_API_KEY
#     }

#     try:
#         resp = requests.get(url, params=params, timeout=10)
#         resp.raise_for_status()
#         data = resp.json()
#         articles = data.get("articles", [])[:page_size]
#         # simplify & return only the fields we need for the template
#         simplified = []
#         for a in articles:
#             simplified.append({
#                 "title": a.get("title"),
#                 "description": a.get("description"),
#                 "url": a.get("url"),
#                 "source": (a.get("source") or {}).get("name"),
#                 "publishedAt": a.get("publishedAt"),
#                 "image": a.get("urlToImage")
#             })
#         return simplified
#     except Exception as e:
#         print("Error fetching news:", e)
#         return []

# app = Flask(__name__)
# app.secret_key = 'your_secret_key_here'  # Replace with a strong secret key
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///weather.db'
# db = SQLAlchemy(app)

# # --------------- Weather API Function ---------------

# def get_weather_data(city):
#     api_key = 'eb42a11f603580606b569dfa11c17adb'  # Replace with your OpenWeatherMap API key
#     url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
#     response = requests.get(url)
#     data = response.json()
#    # print(response.json())  # 👈 add this line to see full API response


#     if data.get("cod") != 200:
#         return None

#     try:
#         lat = data['coord']['lat']
#         lon = data['coord']['lon']

#         tf = TimezoneFinder()
#         timezone_str = tf.timezone_at(lat=lat, lng=lon)
#         if timezone_str:
#             timezone = pytz.timezone(timezone_str)
#             local_time = datetime.now(timezone).strftime('%I:%M %p, %d %b %Y')
#         else:
#             local_time = "Unavailable"

#         return {
#             'city': data['name'],
#             'temperature': data['main']['temp'],
#             'description': data['weather'][0]['description'],
#             'icon': data['weather'][0]['icon'],
#             'country': data['sys']['country'],
#             'humidity': data['main']['humidity'],
#             'local_time': local_time,
#             'lat': lat,   # <-- ADD THIS
#              'lon': lon  
          
#         }
#     except Exception as e:
#         #print("Weather data error:", e)
#         return None

# # --------------- Database Models ---------------

# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(80), unique=True, nullable=False)
#     password = db.Column(db.String(120), nullable=False)
#     cities = db.relationship('City', backref='user', lazy=True)

# class City(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(50), nullable=False)
#     user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# # --------------- Helper Functions ---------------

# def login_required(f):
#     @wraps(f)
#     def decorated(*args, **kwargs):
#         if 'user_id' not in session:
#             flash('Please log in first.', 'warning')
#             return redirect(url_for('login'))
#         return f(*args, **kwargs)
#     return decorated

# def predict_future_temperatures():
#     base_date = datetime.now()
#     predictions = []
#     for i in range(5):
#         date = (base_date + timedelta(days=i)).strftime('%Y-%m-%d')
#         temperature = round(random.uniform(20, 35), 2)
#         predictions.append((date, temperature))
#     return predictions

# # ✅ NOW paste this here
# def get_weather_news():
#     url = "https://newsapi.org/v2/everything"
#     params = {
#         "q": "weather",          # search keyword
#         "sortBy": "publishedAt", # latest news first
#         "apiKey": NEWS_API_KEY,
#         "language": "en",
#         "pageSize": 5            # only 5 latest articles
#     }
#     response = requests.get(url, params=params)
#     data = response.json()

#     # Extract title + URL of each article
#     if "articles" in data:
#         articles = [
#             {"title": article["title"], "url": article["url"]}
#             for article in data["articles"]
#         ]
#         return articles
#     return []



    

# # --------------- Routes ---------------
# @app.route('/')
# def home():
#     return redirect(url_for('weather'))


# # # ✅ Add your new home route anywhere among your other @app.route functions
# # @app.route('/home')
# # def about():
# #     return render_template('home.html')    


# # @app.route('/signup', methods=['GET', 'POST'])
# # def signup():
# #     if request.method == 'POST':
# #         username = request.form['username']
# #         password = request.form['password']
# #         hashed = generate_password_hash(password)

# #         if User.query.filter_by(username=username).first():
# #             flash('Username already exists.', 'danger')
# #             return redirect(url_for('signup'))

# #         new_user = User(username=username, password=hashed)
# #         db.session.add(new_user)
# #         db.session.commit()
# #         flash('Signup successful. Please login.', 'success')
# #         return redirect(url_for('login'))

# #     return render_template('signup.html')

# # @app.route('/login', methods=['GET', 'POST'])
# # def login():
# #     if request.method == 'POST':
# #         username = request.form.get('username')
# #         password = request.form.get('password')

# #         if not username or not password:
# #             flash("Username and password are required.", "danger")
# #             return redirect(url_for('login'))

# #         user = User.query.filter_by(username=username).first()

# #         if user and check_password_hash(user.password, password):
# #             session['user_id'] = user.id
# #             session['user'] = user.username
# #             flash("Logged in successfully", "success")
# #             return redirect(url_for('weather'))
# #         else:
# #             flash("Invalid username or password", "danger")
# #             return redirect(url_for('login'))

# #     return render_template('login.html')

# # @app.route('/logout')
# # def logout():
# #     session.clear()
# #     flash('You have been logged out.', 'success')
# #     return redirect(url_for('login'))




# # @app.route('/weather')
# # # @login_required
# # def weather():
# #     cities = City.query.filter_by(user_id=session['user_id']).all()
# #     weather_data = []

# #     # New arrays for Chart.js
# #     temp_labels = []
# #     temp_values = []
# #     humidity_values = []

# #     for city in cities:   # ✅ fixed indentation
# #         data = get_weather_data(city.name)
# #         if data:
# #             data['city_id'] = city.id  
# #             # --- Add alert logic here ---
# #             temp = data['temperature']
# #             if temp > 35:
# #                 data['alert'] = "Heat Alert: Stay hydrated! 🥵"
# #             elif temp < 16:
# #                 data['alert'] = "Cold Alert: Stay warm! 🥶"
# #             else:
# #                 data['alert'] = None
# #             # ----------------------------

# #             weather_data.append(data)
# #             temp_labels.append(data['city'])
# #             temp_values.append(data['temperature'])
# #             humidity_values.append(data['humidity'])

# #     predictions = predict_future_temperatures()
# #     news_articles = get_weather_news()


# #     return render_template(
# #         'weather.html',
# #         weather_data=weather_data,
# #         predictions=predictions,
# #         user=session.get('user'),
# #         temp_labels=temp_labels,
# #         temp_values=temp_values,
# #         humidity_values=humidity_values,
# #         news_articles=get_weather_news()
# #     )


# @app.route('/weather')
# def weather():
#     cities = City.query.all()  # ← removed user filtering
#     weather_data = []

#     temp_labels, temp_values, humidity_values = [], [], []

#     for city in cities:
#         data = get_weather_data(city.name)
#         if data:
#             data['city_id'] = city.id  
#             temp = data['temperature']
#             if temp > 35:
#                 data['alert'] = "Heat Alert: Stay hydrated! 🥵"
#             elif temp < 16:
#                 data['alert'] = "Cold Alert: Stay warm! 🥶"
#             else:
#                 data['alert'] = None

#             weather_data.append(data)
#             temp_labels.append(data['city'])
#             temp_values.append(data['temperature'])
#             humidity_values.append(data['humidity'])

#     predictions = predict_future_temperatures()
#     news_articles = get_weather_news()

#     return render_template(
#         'weather.html',
#         weather_data=weather_data,
#         predictions=predictions,
#         temp_labels=temp_labels,
#         temp_values=temp_values,
#         humidity_values=humidity_values,
#         news_articles=news_articles
#     )


#     # ✅ Add your new home route anywhere among your other @app.route functions
# @app.route('/home')
# def about():
#     return render_template('home.html')    



# # @app.route('/add_city', methods=['POST'])
# # @login_required
# # def index_post():
# #     city_name = request.form.get('city')

# #     if City.query.filter_by(name=city_name, user_id=session['user_id']).first():
# #         flash('City already added.', 'warning')
# #         return redirect(url_for('weather'))

# #     data = get_weather_data(city_name)

# #     if not data:
# #         flash('City not found or API error.', 'danger')
# #         return redirect(url_for('weather'))

# #     new_city = City(name=city_name, user_id=session['user_id'])
# #     db.session.add(new_city)
# #     db.session.commit()

# #     flash('City added successfully!', 'success')
# #     return redirect(url_for('weather'))

# @app.route('/add_city', methods=['POST'])
# def add_city():
#     city_name = request.form.get('city')

#     if City.query.filter_by(name=city_name).first():
#         flash('City already added.', 'warning')
#         return redirect(url_for('weather'))

#     data = get_weather_data(city_name)
#     if not data:
#         flash('City not found or API error.', 'danger')
#         return redirect(url_for('weather'))

#     new_city = City(name=city_name, user_id=0)  # user_id not used anymore
#     db.session.add(new_city)
#     db.session.commit()

#     flash('City added successfully!', 'success')
#     return redirect(url_for('weather'))


# @app.route('/delete/<int:city_id>', methods=['POST'])
# @login_required
# def delete_city(city_id):
#     city = City.query.filter_by(id=city_id, user_id=session['user_id']).first()
#     if city:
#         db.session.delete(city)
#         db.session.commit()
#         flash(f"{city.name} has been removed.", "success")
#     else:
#         flash("City not found or unauthorized.", "danger")

#     return redirect(url_for('weather'))



# # --------------- Run Server ---------------

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
#     app.run(debug=True)


from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import requests
import random
import os
from timezonefinder import TimezoneFinder
from datetime import datetime, timedelta
import pytz

# ------------------------------------------------
# Load environment variables (for News API Key)
# ------------------------------------------------
load_dotenv("News.env")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
print("News API Key:", NEWS_API_KEY)

# ------------------------------------------------
# Initialize Flask app
# ------------------------------------------------
app = Flask(__name__)
app.secret_key = 'your_secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///weather.db'
db = SQLAlchemy(app)

# ------------------------------------------------
# Weather API Function
# ------------------------------------------------
def get_weather_data(city):
    api_key = 'eb42a11f603580606b569dfa11c17adb'  # Replace with your OpenWeatherMap API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        return None

    try:
        lat = data['coord']['lat']
        lon = data['coord']['lon']

        tf = TimezoneFinder()
        timezone_str = tf.timezone_at(lat=lat, lng=lon)
        if timezone_str:
            timezone = pytz.timezone(timezone_str)
            local_time = datetime.now(timezone).strftime('%I:%M %p, %d %b %Y')
        else:
            local_time = "Unavailable"

        return {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'description': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon'],
            'country': data['sys']['country'],
            'humidity': data['main']['humidity'],
            'local_time': local_time,
            'lat': lat,
            'lon': lon
        }
    except Exception:
        return None

# ------------------------------------------------
# Database Models (Only City)
# ------------------------------------------------
class City(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

# ------------------------------------------------
# Helper Functions
# ------------------------------------------------
def predict_future_temperatures():
    base_date = datetime.now()
    predictions = []
    for i in range(5):
        date = (base_date + timedelta(days=i)).strftime('%Y-%m-%d')
        temperature = round(random.uniform(20, 35), 2)
        predictions.append((date, temperature))
    return predictions

def get_weather_news(query="weather", page_size=5):
    if not NEWS_API_KEY:
        print("NEWS_API_KEY not set. Skipping news fetch.")
        return []

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "pageSize": page_size,
        "sortBy": "publishedAt",
        "language": "en",
        "apiKey": NEWS_API_KEY
    }

    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        articles = data.get("articles", [])[:page_size]
        simplified = []
        for a in articles:
            simplified.append({
                "title": a.get("title"),
                "description": a.get("description"),
                "url": a.get("url"),
                "source": (a.get("source") or {}).get("name"),
                "publishedAt": a.get("publishedAt"),
                "image": a.get("urlToImage")
            })
        return simplified
    except Exception as e:
        print("Error fetching news:", e)
        return []

# ------------------------------------------------
# Routes
# ------------------------------------------------
@app.route('/')
def home():
    return redirect(url_for('weather'))

@app.route('/home')
def about():
    return render_template('home.html')

@app.route('/weather')
def weather():
    cities = City.query.all()
    weather_data = []

    temp_labels, temp_values, humidity_values = [], [], []

    for city in cities:
        data = get_weather_data(city.name)
        if data:
            data['city_id'] = city.id
            temp = data['temperature']
            if temp > 35:
                data['alert'] = "Heat Alert: Stay hydrated! 🥵"
            elif temp < 16:
                data['alert'] = "Cold Alert: Stay warm! 🥶"
            else:
                data['alert'] = None

            weather_data.append(data)
            temp_labels.append(data['city'])
            temp_values.append(data['temperature'])
            humidity_values.append(data['humidity'])

    predictions = predict_future_temperatures()
    news_articles = get_weather_news()

    return render_template(
        'weather.html',
        weather_data=weather_data,
        predictions=predictions,
        temp_labels=temp_labels,
        temp_values=temp_values,
        humidity_values=humidity_values,
        news_articles=news_articles
    )

@app.route('/add_city', methods=['POST'])
def add_city():
    city_name = request.form.get('city')

    if City.query.filter_by(name=city_name).first():
        flash('City already added.', 'warning')
        return redirect(url_for('weather'))

    data = get_weather_data(city_name)
    if not data:
        flash('City not found or API error.', 'danger')
        return redirect(url_for('weather'))

    new_city = City(name=city_name)
    db.session.add(new_city)
    db.session.commit()

    flash('City added successfully!', 'success')
    return redirect(url_for('weather'))

@app.route('/delete/<int:city_id>', methods=['POST'])
def delete_city(city_id):
    city = City.query.filter_by(id=city_id).first()
    if city:
        db.session.delete(city)
        db.session.commit()
        flash(f"{city.name} has been removed.", "success")
    else:
        flash("City not found.", "danger")
    return redirect(url_for('weather'))

# ------------------------------------------------
# Run App
# ------------------------------------------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
