from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)

app.secret_key = 'asfvxzASFBVq2qfqs'

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/diary_programist")
def diary_programist():
    return render_template("notes.html")

@app.route("/submit", methods=["POST"])
def submit():
    if request.method == 'POST':
        diary = {}
        diary['records'] = request.form['records']
        session['diary'] = diary
        return redirect(url_for('diary_programist'))

@app.route('/display_data')
def display_data():
    # Извлекаем словарь из сессии
    diary = session.get('diary', {})
    
    # Отображаем данные на новой странице
    return render_template('display_data.html', diary=diary)

if __name__ == "__main__":
    app.run(debug=True)