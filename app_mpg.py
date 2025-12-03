from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import os

app = Flask(__name__)
CORS(app) 

MODEL_FILE = 'voting_mpg_model_ptbr.pkl' 

if os.path.exists(MODEL_FILE):
    with open(MODEL_FILE, 'rb') as file:
        model = pickle.load(file)
    print(f"✅ Modelo '{MODEL_FILE}' carregado com sucesso!")
else:
    print(f"❌ ERRO: O arquivo '{MODEL_FILE}' não foi encontrado na pasta.")
    model = None

@app.route('/predict_mpg', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"erro": "Modelo não carregado. Verifique o arquivo .pkl"}), 500
    
    data = request.get_json(force=True)
    
    try:
        #Extraindo dados
        potencia = float(data['potencia'])
        peso_kg = float(data['peso_kg'])
        cilindradas = float(data['cilindradas'])
        ano_modelo = float(data['ano_modelo'])

        #Array 2D na ordem exata do treinamento:
        features = np.array([[potencia, peso_kg, cilindradas, ano_modelo]])
        
        prediction_kml = model.predict(features)[0]
        
        return jsonify({
            'status': 'sucesso',
            'km_por_litro_predito': round(prediction_kml, 2)
        })

    except KeyError as e:
        return jsonify({"erro": f"Parâmetro ausente: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"erro_interno": str(e)}), 500

if __name__ == '__main__':
    print("🚀 Servidor Flask rodando...")
    app.run(debug=True, host='0.0.0.0', port=5000)