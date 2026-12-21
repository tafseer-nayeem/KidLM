---
license: apache-2.0
datasets:
- tafseer-nayeem/KidLM-corpus
language:
- en
base_model:
- FacebookAI/roberta-base
pipeline_tag: fill-mask
library_name: transformers
---

# KidLM+

**[KidLM: Advancing Language Models for Children – Early Insights and Future Directions](https://aclanthology.org/2024.emnlp-main.277/)**  
Mir Tafseer Nayeem and Davood Rafiei · University of Alberta  
EMNLP 2024 · [Best Resource Paper Award](https://2024.emnlp.org/program/best_papers/)

[Project website](https://tafseer-nayeem.github.io/KidLM/) · [GitHub](https://github.com/tafseer-nayeem/KidLM) · [Collection](https://huggingface.co/collections/tafseer-nayeem/kidlm-672e5afcdc68cedc1c5df812) · [Corpus](https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus) · [KidLM](https://huggingface.co/tafseer-nayeem/KidLM) · [KidLM+](https://huggingface.co/tafseer-nayeem/KidLM-plus)

## Model description

KidLM+ is a 125M-parameter English masked language model. We continued pretraining RoBERTa-base on the KidLM corpus. Stratified Masking changes how often words are hidden during training. Stopwords stay at 15%, while other vocabulary receives more prediction opportunities.

| Word class | KidLM | KidLM+ |
| --- | ---: | ---: |
| Stopwords | 15% | 15% |
| Dale–Chall easy words outside the stopword list | 15% | **20%** |
| Other words | 15% | **25%** |

## Predict a missing token

```python
from transformers import pipeline

predict = pipeline("fill-mask", model="tafseer-nayeem/KidLM-plus")
for item in predict("On my birthday, I want <mask>.", top_k=3):
    print(item["sequence"], round(item["score"], 4))
```

[Compare all three models](https://github.com/tafseer-nayeem/KidLM/tree/main/examples) or [explore the paper’s examples](https://tafseer-nayeem.github.io/KidLM/#predictions).

## Evaluation

| Model (125M parameters) | Grade 2 | Grade 3 | Grade 4 | Sentiment | Toxicity score |
| --- | ---: | ---: | ---: | ---: | ---: |
| RoBERTa-base | 32.22 | 24.86 | 58.70 | 19.92 | 53.82 |
| KidLM | **21.35** | **20.52** | **30.63** | 27.67 | 65.29 |
| KidLM+ | 22.74 | 21.94 | 33.68 | **62.43** | **66.72** |

Tables 3 and 4 report sentence-level perplexity on Newsela (lower is better) and stereotype-probe scores (higher means more positive sentiment or less toxicity). KidLM+ scored highest on both probe measures among these three models.

## Intended use and limitations

Use the checkpoint for English fill-mask experiments, lexical probes and research on audience-specific pretraining. Token rankings reflect learned associations, not a survey of children’s preferences. Outputs can contain stereotypes or unsuitable language. Review predictions before using them in learning materials.

## Citation

```bibtex
@inproceedings{nayeem-rafiei-2024-kidlm,
  title = {{K}id{LM}: Advancing Language Models for Children {--} Early Insights and Future Directions},
  author = {Nayeem, Mir Tafseer and Rafiei, Davood},
  booktitle = {Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing},
  year = {2024},
  pages = {4813--4836},
  publisher = {Association for Computational Linguistics},
  doi = {10.18653/v1/2024.emnlp-main.277},
  url = {https://aclanthology.org/2024.emnlp-main.277/}
}
```
