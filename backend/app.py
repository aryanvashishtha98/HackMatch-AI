from flask import Flask
from flask_cors import CORS

from database.db import init_db
from routes.participant_routes import participant_bp
from routes.team_routes import team_bp
from routes.judge_routes import judge_bp

app = Flask(__name__)
CORS(app)

init_db()

app.register_blueprint(participant_bp, url_prefix="/api")
app.register_blueprint(team_bp, url_prefix="/api")
app.register_blueprint(judge_bp, url_prefix="/api")


@app.route("/")
def home():
    return {"message": "HackMatch AI Running"}


if __name__ == "__main__":
    app.run(debug=True)