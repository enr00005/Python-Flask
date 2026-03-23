from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple chatbot logic
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi there!"
    elif "how are you" in user_input:
        return "I'm just code, but I'm doing great!"
    elif "robot" in user_input:
        return "I love robotics 🤖"
    elif "are you there" in user_input:
        return "Yes I'm Sir, How can I Help you"
    elif "bye" in user_input:
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.form["msg"]
    response = chatbot_response(user_input)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)