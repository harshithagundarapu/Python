doc1 = "Machine learning is amazing and fun"
doc2 = "Deep learning and machine learning are parts of artificial intelligence"
documents = [doc1, doc2]
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer()
# Fit and transform the documents
tfidf_matrix = vectorizer.fit_transform(documents)
# Display the feature names (terms)
print("Vocabulary:", vectorizer.get_feature_names_out())
# Display TF-IDF matrix
print("TF-IDF Matrix:\n", tfidf_matrix.toarray())
# Compute cosine similarity between the two documents
similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
print("Cosine Similarity between doc1 and doc2:", similarity[0][0])
