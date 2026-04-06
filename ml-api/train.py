import pickle

model = pickle.load(open("fake_news_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

news = input("Enter news artical: ")
news_vector = vectorizer.transform([news])
prediction = model.predict(news_vector)

if prediction[0] == 0:
    print("🟥 Fake News")
else:
    print("🟩 Real News")