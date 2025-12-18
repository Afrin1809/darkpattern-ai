import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("data/dark_patterns.csv")

X = df["text"]
y = df["label"]

vectorizer = TfidfVectorizer(ngram_range=(1,2))
X_vec = vectorizer.fit_transform(X)

model = LogisticRegression()
model.fit(X_vec, y)

pickle.dump(vectorizer, open("model/vectorizer.pkl", "wb"))
pickle.dump(model, open("model/classifier.pkl", "wb"))

print("Model trained and saved")
