from flask import Flask, request, jsonify
from flask_cors import CORS 
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)

MODEL_FILE = 'voting_mpg_model.pkl'

try:
    with open(MODEL_FILE, 'rb') as file:
        model = pickle.load(file)
    print("Modelo MPG carregado com sucesso.")
except Exception as e:
    print(f"Erro ao carregar o modelo: {e}")
    model = None

@app.route('/predict_mpg', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"erro": "Modelo não carregado."}), 500
    
    data = request.get_json(force=True)
    
    try:
        horsepower = data['horsepower']
        weight = data['weight']
        model_year = data['model_year']

        features = np.array([[horsepower, weight, model_year]])
        prediction = model.predict(features)[0]
        
        return jsonify({
            'status': 'sucesso',
            'mpg_predito': round(prediction, 2)
        })

    except KeyError:
        return jsonify({"erro": "Parâmetros ausentes. Envie 'horsepower', 'weight' e 'model_year'."}), 400
    except Exception as e:
        return jsonify({"erro_interno": str(e)}), 500

if __name__ == '__main__':
    print("API de Predição de MPG inicializada...")
    app.run(debug=True, host='0.0.0.0', port=5000)