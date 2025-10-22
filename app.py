from __future__ import annotations

from flask import Flask, render_template, request, redirect, url_for
import datetime
from energy_guide import generate_energy_guide

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    today = datetime.date.today().isoformat()
    return render_template('index.html', today=today)

@app.route('/guide', methods=['POST'])
def guide():
    mood = request.form.get('mood', '').strip()
    date_s = request.form.get('date', '').strip()
    weather = request.form.get('weather', '').strip() or None
    name = request.form.get('name', '').strip() or None

    if not mood:
        return redirect(url_for('index'))

    try:
        date = datetime.date.fromisoformat(date_s) if date_s else datetime.date.today()
    except Exception:
        date = datetime.date.today()

    text = generate_energy_guide(mood, date, weather, name)
    return render_template('result.html', guide=text)

if __name__ == '__main__':
    app.run(debug=True)
