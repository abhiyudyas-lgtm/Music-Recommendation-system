import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors


df = pickle.load(open('df.pkl', 'rb'))

tfidf = TfidfVectorizer(stop_words='english')
vectors = tfidf.fit_transform(df['text'].fillna(''))


model = NearestNeighbors(metric='cosine', algorithm='brute')
model.fit(vectors)


pickle.dump((model, vectors), open('model.pkl', 'wb'))

print("model.pkl created successfully!")