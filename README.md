# movie-recommender

Item-based collaborative filtering on a small made-up ratings table.

## How it works

Cosine similarity between movies, then a similarity-weighted average of the user's own ratings.

## Run

```bash
pip install -r requirements.txt
python main.py
python -m unittest
```

## Example output

```
Star Voyage: predicted 4.3/5
Robot Dawn: predicted 4.0/5
```

## Limitations

The ratings table is made up and tiny, and unrated cells count as zero in the similarity.
