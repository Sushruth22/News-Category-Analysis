from flask import Flask, request, render_template, jsonify
import pickle
import os

app = Flask(__name__)

# Load model and category mapping
try:
    with open('model.pkl', 'rb') as f:
        classifier = pickle.load(f)
    
    with open('v.pkl', 'rb') as f:
        v = pickle.load(f)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    classifier = None
    v = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            data = request.get_json()
            text = data.get('text', '')
            
            if not text:
                return jsonify({'error': 'Please enter some text'}), 400
            
            if classifier is None or v is None:
                return jsonify({'error': 'Model not loaded'}), 500
            
            # Make prediction
            prediction = classifier.predict([text])
            predicted_class = v[prediction[0]]
            
            return jsonify({
                'prediction': predicted_class,
                'text': text
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
