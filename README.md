# Sentence Transformers Search

Search sentences with a hashed embedding, the same flow as a sentence-transformers demo.

People look this up as `sentence transformers github` when they want source code they can run, read, and change.

## Features

- Each sentence is embedded to 8 buckets.
- Search returns the closest sentence.
- An empty index is rejected.
- Identical sentences score above unrelated ones.

## Quick start

```bash
python sentence_transformers_search.py
python test_sentence_transformers_search.py
```

## Example

```python
from sentence_transformers_search import Index
idx = Index()
idx.add("refunds take five days")
print(idx.search("refund window"))
```

## How it fits together

Index.add() stores sentences. search() returns the nearest one.

## Limits

Swap the embedder for a real sentence-transformers model when you want neural vectors.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
