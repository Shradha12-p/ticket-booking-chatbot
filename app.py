from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Temporary storage for booking info
user_data = {"step": 0, "source": "", "destination": "", "date": ""}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    global user_data
    user_msg = request.form["msg"].lower()

    # Conversation flow
    if user_data["step"] == 0:
        if "ticket" in user_msg:
            user_data["step"] = 1
            return jsonify({"reply": "Sure! Please tell me your source city."})
        else:
            return jsonify({"reply": "Hello! I can help you book tickets. Type 'ticket' to start."})

    elif user_data["step"] == 1:
        user_data["source"] = user_msg
        user_data["step"] = 2
        return jsonify({"reply": f"Got it. You are travelling from {user_msg.title()}. Please tell me your destination city."})

    elif user_data["step"] == 2:
        user_data["destination"] = user_msg
        user_data["step"] = 3
        return jsonify({"reply": f"Travelling to {user_msg.title()}. Now, please provide your travel date (DD-MM-YYYY)."})

    elif user_data["step"] == 3:
        user_data["date"] = user_msg
        user_data["step"] = 4
        return jsonify({"reply": f"Booking Summary:\nFrom: {user_data['source'].title()}\nTo: {user_data['destination'].title()}\nDate: {user_data['date']}\n\nType 'confirm' to book or 'cancel' to start over."})

    elif user_data["step"] == 4:
        if "confirm" in user_msg:
            reply = f"✅ Ticket booked successfully!\nFrom: {user_data['source'].title()}\nTo: {user_data['destination'].title()}\nDate: {user_data['date']}"
            user_data = {"step": 0, "source": "", "destination": "", "date": ""}  # reset
            return jsonify({"reply": reply})
        elif "cancel" in user_msg:
            user_data = {"step": 0, "source": "", "destination": "", "date": ""}
            return jsonify({"reply": "❌ Booking cancelled. Type 'ticket' to start again."})
        else:
            return jsonify({"reply": "Please type 'confirm' to book or 'cancel' to start over."})

    return jsonify({"reply": "Something went wrong, try again."})

if __name__ == "__main__":
    app.run(debug=True)
