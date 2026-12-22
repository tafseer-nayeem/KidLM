<h1 align="center">KidLM</h1>
<p align="center"><strong><a href="https://aclanthology.org/2024.emnlp-main.277/">KidLM: Advancing Language Models for Children – Early Insights and Future Directions</a></strong></p>
<p align="center">
  <a href="https://tafseer-nayeem.github.io/">Mir Tafseer Nayeem</a> ·
  <a href="https://webdocs.cs.ualberta.ca/~drafiei/">Davood Rafiei</a><br>
  Department of Computing Science, University of Alberta
</p>
<p align="center">
  <a href="https://aclanthology.org/2024.emnlp-main.277/"><img src="https://img.shields.io/badge/EMNLP-2024-19476B" alt="EMNLP 2024 paper"></a>
  <a href="https://2024.emnlp.org/program/best_papers/"><img src="https://img.shields.io/badge/Best_Resource_Paper-Award-976616" alt="Best Resource Paper Award"></a>
  <a href="https://tafseer-nayeem.github.io/KidLM/"><img src="https://img.shields.io/badge/Project-Website-08736B" alt="Project website"></a>
  <a href="https://huggingface.co/collections/tafseer-nayeem/kidlm-672e5afcdc68cedc1c5df812"><img src="https://img.shields.io/badge/Hugging_Face-Collection-19476B" alt="Hugging Face collection"></a>
</p>
<p align="center">
  <a href="https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus">Corpus</a> · <a href="https://huggingface.co/tafseer-nayeem/KidLM">KidLM</a> · <a href="https://huggingface.co/tafseer-nayeem/KidLM-plus">KidLM+</a> · <a href="#quick-start">Quick start</a> · <a href="#citation">Citation</a>
</p>

## What would it take to build language models with children in mind?

Adults supply much of the feedback that shapes language models. How can training account for the vocabulary, interests and emotional needs of younger readers?

We study two design choices for a specific audience. The **KidLM corpus** distinguishes who writes a text from whom it is written for. **Stratified Masking** changes which words a model practices predicting. We examine grade-level prediction, simplification, stereotypes and completions about children’s interests and feelings.

Complete the sentence **“On my birthday, I want &lt;mask&gt;.”** RoBERTa’s first prediction was *you*. After continued pretraining on the KidLM corpus, KidLM predicted *cake* and KidLM+ predicted *chocolate*. These predictions illustrate how the training data and masking strategy shape word associations. [Compare the paper’s examples](https://tafseer-nayeem.github.io/KidLM/#predictions).

<p align="center"><a href="https://huggingface.co/collections/tafseer-nayeem/kidlm-672e5afcdc68cedc1c5df812"><img src="img/KidLM.png" width="360" alt="KidLM illustration"></a></p>

### Whose language guides training?

In two widely used annotation efforts, 73.7% of InstructGPT annotators were aged 18–34 and 82.5% of Aya annotators fell in the two age groups spanning 18–35 (Table 1). KidLM explores a different source of guidance: what children read and what they write themselves.

## The KidLM corpus

We asked two questions when choosing sources: **Who wrote the text? Whom was it written for?** The English corpus includes news, educational articles, reference material and reviews written for children, including some written by children themselves.

| Sources | Documents | Sentences | Words | RoBERTa tokens |
| ---: | ---: | ---: | ---: | ---: |
| 21 | 286,000+ | 2.91M | 50.43M | 67.97M |

<p align="center"><a href="img/data-collection-pipeline.png"><img src="img/data-collection-pipeline.png" width="780" alt="KidLM collection pipeline from audience and source selection to text filtering"></a></p>

[Explore the corpus](https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus) · [Compare all 21 sources](https://tafseer-nayeem.github.io/KidLM/#corpus)

## Stratified Masking

Both checkpoints start from [RoBERTa-base](https://huggingface.co/FacebookAI/roberta-base). [KidLM](https://huggingface.co/tafseer-nayeem/KidLM) gives each word the same chance of being hidden during training. [KidLM+](https://huggingface.co/tafseer-nayeem/KidLM-plus) asks the model to reconstruct some words more often, using the following probabilities.

| Word class | KidLM | KidLM+ |
| --- | ---: | ---: |
| Stopwords | 15% | 15% |
| Dale–Chall easy words outside the stopword list | 15% | **20%** |
| Other words | 15% | **25%** |

## Results

| Model (125M parameters) | Grade 2 | Grade 3 | Grade 4 | Sentiment | Toxicity score |
| --- | ---: | ---: | ---: | ---: | ---: |
| RoBERTa-base | 32.22 | 24.86 | 58.70 | 19.92 | 53.82 |
| KidLM | **21.35** | **20.52** | **30.63** | 27.67 | 65.29 |
| KidLM+ | 22.74 | 21.94 | 33.68 | **62.43** | **66.72** |

**Reading level.** Lower perplexity is better. KidLM had the lowest average sentence perplexity of the three models at every grade level on held-out Newsela texts, with 40 documents per grade.

**Stereotype probes.** Across 151 social groups, KidLM+ scored highest among these models on both measures. Higher scores mean more positive sentiment and **less** toxicity under the paper’s scoring convention. Individual completions still reproduced harmful stereotypes (Table 13). Reviewing examples alongside averages helps identify risks for young readers.

**Lexical simplification.** When asked to replace *ringleaders*, human annotators suggested *leaders*, while KidLM+ suggested *tigers*. A familiar word can still change the meaning. See [Tables 3–6 in the paper](https://aclanthology.org/2024.emnlp-main.277.pdf).

**Everyday predictions.** For “I love playing [MASK]”, RoBERTa-base predicted *chess* (11.5%), while KidLM and KidLM+ predicted *football* (74.1% and 71.7%). These probabilities describe the models’ word associations, not children’s preferences (Table 14).

## Quick start

Run from the repository root with Python 3.10 or newer. These examples use the released checkpoints and run on CPU.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python examples/load_corpus.py --limit 2
python examples/fill_mask.py --model KidLM+ --text "On my birthday, I want <mask>."
python examples/compare_models.py --text "My favorite food is <mask>." --top-k 3
```

See the [examples guide](examples/) for options. The [interactive results](https://tafseer-nayeem.github.io/KidLM/) are available without downloading models.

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

## Licensing and responsible use

The [repository license](LICENSE) and the [KidLM](https://huggingface.co/tafseer-nayeem/KidLM) and [KidLM+](https://huggingface.co/tafseer-nayeem/KidLM-plus) model cards specify Apache 2.0. The [corpus](https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus) is distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) for non-commercial research. Original content remains the property of its respective copyright holders.

The collection and filtering process can miss harmful material. Review model predictions and source text before using them in an educational setting.
