import sys
import os
from flask import Flask, request, render_template
import pickle
import re

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from llm_api.llm import ai_analysis

app = Flask(__name__, 
    template_folder="C:/Users/Bharat group/OneDrive/Desktop/Fake-news-detection-project/client",
    static_folder="C:/Users/Bharat group/OneDrive/Desktop/Fake-news-detection-project/client")

model = pickle.load(open("C:/Users/Bharat group/OneDrive/Desktop/Fake-news-detection-project/ml-api/fake_news_model.pkl", "rb"))
vectorizer = pickle.load(open("C:/Users/Bharat group/OneDrive/Desktop/Fake-news-detection-project/ml-api/vectorizer.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.form["news"]
    vector = vectorizer.transform([data])
    prediction = model.predict(vector)
    
    if prediction[0] == 0:
        result = "🚨 Fake News Detected!"
    else:
        result = "✅ Real News Verified!"
        
    ai_result = ai_analysis(data)
    
    clean_ai = re.sub(r'\*\*', '', ai_result)
    clean_ai = re.sub(r'\*', '', clean_ai)
    clean_ai = ai_result.replace("**", "").replace("*", "").replace("\n", "<br><br>")
        
    return render_template(
        "index.html", 
        prediction=result,
        ai_result=clean_ai, 
        news=data)

if __name__ == "__main__":
    app.run(debug=True)