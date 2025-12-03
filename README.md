# ⛽ ConsPredict IA - Previsão de Consumo de Combustível

Este projeto é uma aplicação *End-to-End* de Machine Learning desenvolvida para prever a eficiência de combustível de veículos (em **Km/L**).

Utiliza uma arquitetura moderna separando o motor de Inteligência Artificial (Backend em Python/Flask) da interface de usuário (Frontend em HTML/JS), garantindo performance e usabilidade.

---

## 🧠 O Cérebro: Machine Learning (Ensemble)

Diferente de abordagens simples, este projeto utiliza uma técnica avançada chamada **Voting Regressor (Ensemble)**. O modelo combina a "opinião" de dois algoritmos distintos para gerar uma predição mais robusta:

1.  **K-Nearest Neighbors (KNN):** Prediz com base na similaridade com veículos históricos (vizinhos).
2.  **Decision Tree (Árvore de Decisão):** Prediz com base em regras hierárquicas (ex: "Se peso > 2000kg...").

### 📊 Performance do Modelo
Após tratamento de dados e remoção de *outliers* via IQR:
* **R² Score (Precisão):** 83.2%
* **Erro Médio (MAE):** ~1.01 km/l
* **Dataset Utilizado:** Auto MPG (UCI Machine Learning Repository), adaptado para unidades brasileiras (Kg e Km/L).

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.10+
* **Bibliotecas ML:** `scikit-learn`, `pandas`, `numpy`, `seaborn`
* **Backend API:** Flask + Flask-CORS
* **Frontend:** HTML5, CSS3, JavaScript (Fetch API)
* **Persistência:** Pickle (`.pkl`)

---

## 🚀 Como Executar o Projeto

O projeto funciona em duas partes que devem rodar simultaneamente.

### Pré-requisitos
Instale as dependências necessárias:
```bash
pip install flask flask-cors scikit-learn pandas numpy requests
Passo 1: Iniciar a API (Backend)
No terminal, dentro da pasta do projeto:

Bash

python app_mpg.py
O servidor iniciará em http://127.0.0.1:5000.

Passo 2: Acessar a Interface (Frontend)
Abra o arquivo index.html diretamente no seu navegador (duplo clique).

📂 Estrutura de Arquivos
treinamento.ipynb (ou script Python): Código usado no Google Colab para limpar dados, treinar e exportar o modelo.

voting_mpg_model_ptbr.pkl: O arquivo binário contendo o modelo treinado.

app_mpg.py: O servidor Flask que carrega o .pkl e recebe requisições.

index.html: A interface visual para o usuário final.

⚙️ Funcionalidades de Usabilidade
Conversão Automática: O modelo treinado já opera nativamente em Quilogramas e Km/L, eliminando a necessidade de conversão mental por parte do usuário brasileiro.

Validação de Dados: O sistema impede entradas inválidas.

Feedback Visual: Exibe o consumo estimado com destaque visual.

Autor: Nathan Lacerda da Silva
Disciplina: Inteligência Artificial