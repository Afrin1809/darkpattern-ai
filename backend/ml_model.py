import pickle

vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))
model = pickle.load(open("model/classifier.pkl", "rb"))

def ml_predict(text):
    vec = vectorizer.transform([text])
    return model.predict(vec)[0]
