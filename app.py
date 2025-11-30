from flask import Flask, render_template, request
import datetime

app = Flask(__name__)

def get_zodiac_sign(day, month):
    if month == 12:
        if day < 22:
            return "Sagittarius"
        else:
            return "Capricorn"
    elif month == 1:
        if day < 20:
            return "Capricorn"
        else:
            return "Aquarius"
    elif month == 2:
        if day < 19:
            return "Aquarius"
        else:
            return "Pisces"
    elif month == 3:
        if day < 21:
            return "Pisces"
        else:
            return "Aries"
    elif month == 4:
        if day < 20:
            return "Aries"
        else:
            return "Taurus"
    elif month == 5:
        if day < 21:
            return "Taurus"
        else:
            return "Gemini"
    elif month == 6:
        if day < 21:
            return "Gemini"
        else:
            return "Cancer"
    elif month == 7:
        if day < 23:
            return "Cancer"
        else:
            return "Leo"
    elif month == 8:
        if day < 23:
            return "Leo"
        else:
            return "Virgo"
    elif month == 9:
        if day < 23:
            return "Virgo"
        else:
            return "Libra"
    elif month == 10:
        if day < 23:
            return "Libra"
        else:
            return "Scorpio"
    elif month == 11:
        if day < 22:
            return "Scorpio"
        else:
            return "Sagittarius"

def generate_horoscope(zodiac_sign):
    # This is a placeholder for actual horoscope generation.
    horoscopes = {
        "Aries": "Today is a good day to start something new.",
        "Taurus": "Be patient and persistent, and you will achieve your goals.",
        "Gemini": "Your communication skills will be in high demand today.",
        "Cancer": "Spend time with loved ones and nurture your relationships.",
        "Leo": "Your confidence will attract positive attention.",
        "Virgo": "Pay attention to details and stay organized.",
        "Libra": "Seek balance and harmony in your interactions.",
        "Scorpio": "Trust your intuition and explore your inner self.",
        "Sagittarius": "Embrace adventure and expand your horizons.",
        "Capricorn": "Focus on your career and long-term goals.",
        "Aquarius": "Connect with friends and contribute to your community.",
        "Pisces": "Tap into your creativity and express your emotions."
    }
    return horoscopes.get(zodiac_sign, "Sorry, horoscope not available for this sign.")

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        day = int(request.form['day'])
        month = int(request.form['month'])
        zodiac_sign = get_zodiac_sign(day, month)
        horoscope = generate_horoscope(zodiac_sign)
        return render_template('index.html', zodiac_sign=zodiac_sign, horoscope=horoscope)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)