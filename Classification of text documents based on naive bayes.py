from sklearn.datasets import fetch_20newsgroups
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report
categories = ['sci.space', 'rec.sport.hockey', 'comp.graphics', 'alt.atheism']
newsgroups = fetch_20newsgroups(subset='all', categories=categories, shuffle=True, 
random_state=42)
print(f"Total documents: {len(newsgroups.data)}")
print(f"Target classes: {newsgroups.target_names}")
X_train, X_test, y_train, y_test = train_test_split (
 newsgroups.data, newsgroups.target, test_size=0.2, random_state=42 )
vectorizer = TfidfVectorizer(stop_words='english')
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)
nb = MultinomialNB()
nb.fit(X_train_tfidf, y_train)
y_pred = nb.predict(X_test_tfidf)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred, target_names=newsgroups.target_names))
for i in range(5):
 print("\nText:\n", X_test[i])
 print("Actual:", newsgroups.target_names[y_test[i]])
 print("Predicted:", newsgroups.target_names[y_pred[i]])
