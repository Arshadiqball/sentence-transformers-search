"""Nearest-sentence search with hashed embeddings."""
from __future__ import annotations
import hashlib
import re

def embed(text: str) -> list[int]:
    vector = [0] * 8
    for token in re.findall(r"[a-z0-9]+", text.lower()):
        vector[hashlib.sha256(token.encode()).digest()[0] % 8] += 1
    return vector

class Index:
    def __init__(self) -> None:
        self.rows: list[tuple[str, list[int]]] = []
    def add(self, sentence: str) -> None:
        text = sentence.strip()
        if len(text.split()) < 2:
            raise ValueError("sentence required")
        self.rows.append((text, embed(text)))
    def search(self, query: str) -> str:
        if not self.rows or not query.strip():
            raise ValueError("index and query required")
        vector = embed(query)
        best = max(self.rows, key=lambda row: sum(a * b for a, b in zip(vector, row[1])))
        if sum(a * b for a, b in zip(vector, best[1])) <= 0:
            raise LookupError("no close sentence")
        return best[0]

def main() -> None:
    index = Index()
    index.add("refunds take five days")
    print(index.search("refund window"))

if __name__ == "__main__":
    main()
