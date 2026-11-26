from flask import Flask, render_template

# Шаблоны находятся в общей директории storage,
# которая монтируется в контейнер через Docker Compose.
app = Flask(__name__, template_folder="/storage")


@app.route("/")
@app.route("/hello")
def hello_world():
    return render_template("index.html", source_app="app1")


if __name__ == "__main__":
    # Слушаем все сетевые интерфейсы контейнера.
    app.run(host="0.0.0.0", port=8080, debug=False)
