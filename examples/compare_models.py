"""Compare the same prompt across the baseline and both KidLM checkpoints."""
from fill_mask import MODELS, arguments, predict


if __name__ == "__main__":
    options = arguments(compare=True)
    for model in MODELS:
        predict(model, options)
