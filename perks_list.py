from flask import Flask, jsonify, render_template, request
from main import *

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("perks_list.html", survivors=get_survivors(), survivor_names = survivor_names, perks_dict = get_perks_dict())

if __name__ == "__main__":
    app.run(debug=False)