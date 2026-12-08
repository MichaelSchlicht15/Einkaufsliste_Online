
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return """
    <html lang="de">
        <head>
            <meta charset="UTF-8">
            <title>Einkaufsliste Online</title>
        </head>
        <body style="background-color: #181818;
                     color: white;
                     font-family: Arial;
                     text-align: center;
                     padding: 80px;">

            <h1 style="color: #ed790c;">
                Einkaufsliste Online
            </h1>

            <h2>Michael Schlicht</h2>

            <p>Entwicklungsumgebung erfolgreich eingerichtet.</p>

            <p style="color: lightgreen;">
                Flask-Webserver funktioniert!
            </p>

        </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
