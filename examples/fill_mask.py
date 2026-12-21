"""Predict a single masked token using a public KidLM checkpoint."""
import argparse

MODELS = {
    "RoBERTa": "FacebookAI/roberta-base",
    "KidLM": "tafseer-nayeem/KidLM",
    "KidLM+": "tafseer-nayeem/KidLM-plus",
}


def arguments(compare=False):
    parser = argparse.ArgumentParser(description="Rank completions for one <mask>.")
    if not compare:
        parser.add_argument("--model", choices=MODELS, default="KidLM+")
    parser.add_argument("--text", default="On my birthday, I want <mask>.")
    parser.add_argument("--top-k", type=int, choices=range(1, 21), default=5)
    args = parser.parse_args()
    if args.text.count("<mask>") != 1:
        parser.error("Include exactly one <mask> in --text.")
    return args


def predict(name, args):
    from transformers import pipeline

    predictor = pipeline("fill-mask", model=MODELS[name], device=-1)
    print(f"\n{name}")
    for prediction in predictor(args.text, top_k=args.top_k):
        print(f"{prediction['score']:7.2%}  {prediction['sequence']}")


if __name__ == "__main__":
    options = arguments()
    predict(options.model, options)
