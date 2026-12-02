from flask import Flask, jsonify, render_template, request
from main import *

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", survivors=get_survivors(), survivor_names = survivor_names, perks_dict = get_perks_dict())


@app.route("/api/randomize", methods=["POST"])
def api_randomize():
    data = request.get_json(silent=True) or {}
    survivor_flags = data.get("survivors", {})
    return jsonify(randomize(survivor_flags))

@app.route("/test")
def surv_list():
    return render_template("perks_list.html",perks_dict = get_perks_dict(), survivors=get_survivors(),survivor_names = survivor_names)

if __name__ == "__main__":
    app.run(debug=False)