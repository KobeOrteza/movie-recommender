"""Item-based collaborative filtering on a small made-up ratings table."""
import numpy as np

movies = ["Space War", "Robot Dawn", "Star Voyage", "Love in Paris", "Summer Wedding", "The Proposal"]
ratings = np.array([  # rows are users, 0 means not rated
    [5, 4, 0, 1, 0, 1], [4, 5, 5, 0, 1, 0], [5, 0, 4, 1, 1, 0],
    [1, 0, 1, 5, 4, 5], [0, 1, 0, 4, 5, 4], [1, 1, 0, 5, 0, 4]], float)

norm = np.linalg.norm(ratings, axis=0)
similarity = ratings.T @ ratings / np.outer(norm, norm)

def recommend(user, n=2):
    rated = user > 0
    scores = similarity[:, rated] @ user[rated] / similarity[:, rated].sum(1)
    return [(movies[i], scores[i]) for i in np.argsort(-scores) if not rated[i]][:n]

for title, score in recommend(np.array([5, 0, 0, 1, 0, 0], float)):
    print(f"{title}: predicted {score:.1f}/5")
