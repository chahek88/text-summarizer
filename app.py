from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

API_KEY = "AIzaSyDGhRkZqogiV8It0jiwa-AgTsKC8GSnDc4"  

app = Flask(__name__)
CORS(app)
genai.configure(api_key=API_KEY)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json()
    text = data.get('text', '')

    if not text.strip():
        return jsonify({'summary': "No text provided."})

    words = text.split()
    if len(words) > 1000:
        text = " ".join(words[:1000])

    prompt = (
        "Read the following text and rewrite it in very simple, easy-to-understand English. "
        "Use short sentences, clear words, and make it concise while keeping the main points. "
        "Keep length smaller than the original text. "
        "Do not keep the original sentences as-is. Text:\n\n" + text
    )

    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        response = model.generate_content(prompt)
        summary = response.text.strip()
        return jsonify({'summary': summary})

    except Exception as e:
        print("Error calling Gemini API:", e)
        return jsonify({
            'summary': "Error summarizing text. Please check your API key and network connection."
        })

if __name__ == '__main__':
    app.run(debug=True)
    

