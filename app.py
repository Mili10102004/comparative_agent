from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai
import os

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Default system prompt
SYSTEM_PROMPT = """You are a structured and professional AI assistant.
When you respond, always use:
1. Bulleted key points
2. Clear structure with numbered sections
3. Concise and factual language
If the user asks for creative text, respond with elegance and brevity.
"""

# Home route
@app.route('/')
def index():
    return render_template('index.html')

# Chat route
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get("message")
    mode = data.get("mode")  # "user_only" or "system_plus_user"

    if not user_message:
        return jsonify({"response": "Please enter a valid prompt."}), 400

    try:
        # Select model
        model = genai.GenerativeModel("gemini-2.5-flash")

        if mode == "system_plus_user":
            final_prompt = f"{SYSTEM_PROMPT}\nUser: {user_message}"
        else:
            final_prompt = user_message

        # Generate response
        response = model.generate_content(final_prompt)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
