from flask import Flask, render_template, request, jsonify
from app import main_logic  # Ye function tumhare app.py me hona chahiye jo ek input return kare

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.form["user_input"]
    answer, source, confidence = main_logic(user_input)  # Ye function tumhare logic se return karega
    return jsonify({
        "answer": answer,
        "source": source,
        "confidence": confidence
    })

if __name__ == "__main__":
    app.run(debug=True)
