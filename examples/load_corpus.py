"""Preview a few KidLM documents without loading the whole split into memory."""
import argparse

from datasets import load_dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    corpus = load_dataset("tafseer-nayeem/KidLM-corpus", split="train", streaming=True)
    for document in corpus.take(args.limit):
        excerpt = " ".join(document["text"].split())[:160]
        print(f"{document['_id']}: {excerpt}")


if __name__ == "__main__":
    main()
