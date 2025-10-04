from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    """
    Renders the main page with the world clocks.
    """
    # A list of 25 major cities with their timezones and country codes
    # Country codes are ISO 3166-1 alpha-2 for flag sourcing
    cities = [
        {"name": "Tokyo", "timezone": "Asia/Tokyo", "country": "Japan", "cc": "jp"},
        {"name": "New York", "timezone": "America/New_York", "country": "USA", "cc": "us"},
        {"name": "London", "timezone": "Europe/London", "country": "UK", "cc": "gb"},
        {"name": "Paris", "timezone": "Europe/Paris", "country": "France", "cc": "fr"},
        {"name": "Sydney", "timezone": "Australia/Sydney", "country": "Australia", "cc": "au"},
        {"name": "Beijing", "timezone": "Asia/Shanghai", "country": "China", "cc": "cn"},
        {"name": "Moscow", "timezone": "Europe/Moscow", "country": "Russia", "cc": "ru"},
        {"name": "Dubai", "timezone": "Asia/Dubai", "country": "UAE", "cc": "ae"},
        {"name": "Singapore", "timezone": "Asia/Singapore", "country": "Singapore", "cc": "sg"},
        {"name": "Cairo", "timezone": "Africa/Cairo", "country": "Egypt", "cc": "eg"},
        {"name": "Rio de Janeiro", "timezone": "America/Sao_Paulo", "country": "Brazil", "cc": "br"},
        {"name": "New Delhi", "timezone": "Asia/Kolkata", "country": "India", "cc": "in"},
        {"name": "Rome", "timezone": "Europe/Rome", "country": "Italy", "cc": "it"},
        {"name": "Berlin", "timezone": "Europe/Berlin", "country": "Germany", "cc": "de"},
        {"name": "Toronto", "timezone": "America/Toronto", "country": "Canada", "cc": "ca"},
        {"name": "Mexico City", "timezone": "America/Mexico_City", "country": "Mexico", "cc": "mx"},
        {"name": "Seoul", "timezone": "Asia/Seoul", "country": "South Korea", "cc": "kr"},
        {"name": "Jakarta", "timezone": "Asia/Jakarta", "country": "Indonesia", "cc": "id"},
        {"name": "Istanbul", "timezone": "Europe/Istanbul", "country": "Turkey", "cc": "tr"},
        {"name": "Buenos Aires", "timezone": "America/Argentina/Buenos_Aires", "country": "Argentina", "cc": "ar"},
        {"name": "Johannesburg", "timezone": "Africa/Johannesburg", "country": "South Africa", "cc": "za"},
        {"name": "Los Angeles", "timezone": "America/Los_Angeles", "country": "USA", "cc": "us"},
        {"name": "Hong Kong", "timezone": "Asia/Hong_Kong", "country": "Hong Kong", "cc": "hk"},
        {"name": "Bangkok", "timezone": "Asia/Bangkok", "country": "Thailand", "cc": "th"},
        {"name": "Amsterdam", "timezone": "Europe/Amsterdam", "country": "Netherlands", "cc": "nl"},
    ]
    return render_template('index.html', cities=cities)

if __name__ == '__main__':
    app.run(debug=True)

