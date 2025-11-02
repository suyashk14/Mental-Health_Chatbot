from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)
sentiment_analyzer = pipeline("sentiment-analysis")

def generate_empathetic_response(user_message: str) -> str:
    result = sentiment_analyzer(user_message)[0]
    
    label = result['label']
    if label == "POSITIVE":
        return ("I'm happy to hear that! Keep focusing on things that make you feel good.")
    elif label == "NEGATIVE":
        return ("I'm sorry you're feeling down . Remember, tough times don't last forever. "
                "If you need someone to talk to, try reaching out to a friend or helpline .")
    else:
        return ("It's okay to have mixed emotions . Take a deep breath and remember, you’re doing your best.")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.form.get('message')
    if not user_input:
        return jsonify({'response': "Please say something so I can help ."})
    reply = generate_empathetic_response(user_input)
    return jsonify({'response': reply})

if __name__ == '__main__':
    app.run(debug=True)
