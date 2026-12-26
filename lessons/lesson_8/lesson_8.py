from flask import Flask

app = Flask(__name__)  # створюємо веб-додаток

@app.route("/")        # URL "/"
def index():
    return "Hello, Flask!"  # що повернути користувачу

app.run(debug=True)    # запускаємо локальний сервер

