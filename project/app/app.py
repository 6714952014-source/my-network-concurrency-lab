from flask import Flask, render_template, request
import threading
import os

app = Flask(__name__)
log_lock = threading.Lock()

# log.txt อยู่โฟลเดอร์เดียวกับ app.py (project/app/log.txt)
LOG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/button_click", methods=["POST"])
def button_click():
    button = request.form.get("button")
    print(f"Received: {button}", flush=True)
    with log_lock:
        with open(LOG_PATH, "a", encoding="utf-8") as log_file:
            log_file.write(f"Button {button} clicked\n")
    return "Logged", 200

if __name__ == "__main__":
    print("Log file:", LOG_PATH, flush=True)
    app.run(host="0.0.0.0", port=5000)