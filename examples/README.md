# Explore KidLM

Run these commands from the [repository root](../README.md#quick-start) after installing the requirements. Inference runs on CPU. The first run downloads the requested checkpoint to the Hugging Face cache.

| Script | What it shows |
| --- | --- |
| [load_corpus.py](load_corpus.py) | Document IDs and short excerpts from the streaming training split |
| [fill_mask.py](fill_mask.py) | Ranked predictions and token probabilities from one model |
| [compare_models.py](compare_models.py) | The same prompt evaluated sequentially with RoBERTa, KidLM and KidLM+ |

```bash
python examples/load_corpus.py --limit 2
python examples/fill_mask.py --model KidLM --text "My favorite food is <mask>."
python examples/compare_models.py --text "I am scared of <mask>." --top-k 3
```

Use exactly one `<mask>`. The model choices are `RoBERTa`, `KidLM` and `KidLM+` (default). Each probability refers to a token in context. The top few probabilities need not sum to 100%.

For a small experiment, keep the sentence structure constant and change the topic. Compare the top predictions and their probabilities across models. The [project page](https://tafseer-nayeem.github.io/KidLM/#predictions) shows the paper’s original results; checkpoint or library differences can affect a fresh run.
