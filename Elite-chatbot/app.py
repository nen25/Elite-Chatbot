from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    reply = f"You said: {user_message}"  # Replace this with real logic if needed
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
