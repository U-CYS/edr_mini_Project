from flask import Flask, request, jsonify, render_template
from detection_engine import analyze
from database import save_log, get_logs

app = Flask(__name__, template_folder="../dashboard/templates")

@app.route("/log", methods=["POST"])
def receive_log():
    data = request.json
    result = analyze(data)

    data["analysis"] = result
    save_log(data)

    return jsonify({"status": "received"})

@app.route("/")
def dashboard():
    return render_template("index.html", logs=get_logs())

if __name__ == "__main__":
    app.run(debug=True)