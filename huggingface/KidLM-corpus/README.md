---
license: cc-by-nc-sa-4.0
language:
- en
size_categories:
- 100K<n<1M
configs:
- config_name: default
  data_files:
  - split: train
    path:
    - data/train.json
task_categories:
- text-generation
tags:
- Human-centered NLP
- KidLM (corpus)
- Language Models for Children
- User-Centric Data Collection Pipeline
pretty_name: KidLM (corpus) - Advancing Language Models for Children
---

# KidLM corpus

**[KidLM: Advancing Language Models for Children – Early Insights and Future Directions](https://aclanthology.org/2024.emnlp-main.277/)**  
Mir Tafseer Nayeem and Davood Rafiei · University of Alberta  
EMNLP 2024 · [Best Resource Paper Award](https://2024.emnlp.org/program/best_papers/)

[Project website](https://tafseer-nayeem.github.io/KidLM/) · [GitHub](https://github.com/tafseer-nayeem/KidLM) · [Collection](https://huggingface.co/collections/tafseer-nayeem/kidlm-672e5afcdc68cedc1c5df812) · [Corpus](https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus) · [KidLM](https://huggingface.co/tafseer-nayeem/KidLM) · [KidLM+](https://huggingface.co/tafseer-nayeem/KidLM-plus)

## Dataset description

The KidLM corpus contains English material written for children and, in some cases, by children. The 21 sources include news, book reviews, science articles and reference texts. We used this corpus to continue pretraining RoBERTa-base with two different masking strategies.

| Documents | Sentences | Words | RoBERTa tokens |
| ---: | ---: | ---: | ---: |
| 286,000+ | 2.91M | 50.43M | 67.97M |

## Preview the training split

```python
from datasets import load_dataset

corpus = load_dataset("tafseer-nayeem/KidLM-corpus", split="train", streaming=True)
for row in corpus.take(2):
    print(row["_id"], row["text"][:160])
```

## Dataset Structure

### Data Instances

One example from our KidLM (corpus) is given below in JSON format. 

```json
    {
        "_id": 6,
        "text": "Dink, Josh, and Ruth Rose are on their fun and exciting mystery! Dink has Josh and Ruth Rose to help him with his mystery. Josh likes to eat. Ruth Rose dresses all in one color including her headband. The fifth envelope has something fishy with it. It’s empty but it has something behind the stamps. Read to find out what happens. I think Dink, Josh, and Ruth Rose are curious, excited, happy, and sometimes playful. They are best friends and they want to help each other whatever comes their way. I like this book because Ron Roy has a series called A to Z Mysteries. The series always has a new crime to solve. This book connects to my life because I love solving mysteries. And I have mysteries to solve at my house, a lot of them. Ron Roy is a great writer. I bet he knows a lot about mysteries because his books are very suspenseful. Once you get into the story the crime unfolds but you don’t know who did it until the very end. My favorite part was when they get to drag the criminals off to jail. I can’t tell you who it is because that is telling too much.I would recommend this book for ages 5-18 because they might like mysteries too. And they might want to learn more about solving a crime."
    }
```

### Data Fields

-  `_id` (int): unique identifier for this sample from KidLM (corpus).
-  `text` (string): the main text content of the document.

---

## User-Centric Data Collection Pipeline


The collection pipeline considers the author, the intended audience and the editorial process of each source.

<p align="center">
  <img src="https://huggingface.co/datasets/tafseer-nayeem/KidLM-corpus/resolve/main/data-collection-pipeline.png" alt="User-Centric Data Collection Pipeline for our KidLM (corpus)." width="650" title="User-Centric Data Collection Pipeline for our KidLM (corpus).">
</p>

- **Content Sources**: Includes text specifically written for and occasionally by children.

- **Thorough Review**: All content is reviewed and validated by website editors or moderators.

- **Ensuring Suitability**: Emphasis on appropriateness, avoiding sensationalism or inappropriate material.

- **Two Key Aspects**:
  - **"Who?"**: Demographics and intentions of content creators.
  - **"Whom?"**: Intended audience, ensuring the content is suitable for children.

---

## Dataset Statistics

Document and sentence counts by source (Table 10 of the paper):


| SN. | Data Sources                          | #Docs   | #Sents   | Avg. #Sents                         | Avg. #Words                          |
|-----|---------------------------------------|---------|----------|-------------------------------------|--------------------------------------|
| 1   | [CBC Kids](https://www.cbc.ca/kids/)                  | 262     | 5,959    | 22.74 (± 16.33)                     | 349.63 (± 252.02)                    |
| 2   | [CBC Kids News](https://www.cbc.ca/kidsnews/)        | 2,559   | 62,293   | 24.34 (± 15.04)                     | 531.2 (± 339.02)                     |
| 3   | [Curious Times](https://curioustimes.in/)            | 8,493   | 107,649  | 12.68 (± 11.13)                     | 206.23 (± 179.84)                    |
| 4   | [The Kids News](https://htekidsnews.com/)            | 450     | 12,776   | 28.39 (± 20.26)                     | 554.79 (± 381.31)                    |
| 5   | [Kids Frontiers](https://kids.frontiersin.org/)      | 1,210   | 121,156  | 100.13 (± 21.83)                    | 2240.82 (± 481.03)                   |
| 6   | [Kids News & Reviews](https://kidsnewsandreviews.com/) | 84      | 5,004    | 59.57 (± 40.99)                     | 1267.42 (± 895.29)                   |
| 7   | [Kids’ News NYC](https://kidsnewsnyc.com/)           | 238     | 7,708    | 32.39 (± 21.29)                     | 692.54 (± 456.23)                    |
| 8   | [Kids News (India)](https://kidsnews.top/)           | 2,637   | 32,324   | 12.26 (± 14.35)                     | 226.59 (± 255.4)                     |
| 9   | [Kids Press](https://kpcnotebook.scholastic.com/)    | 1,628   | 39,738   | 24.41 (± 11.81)                     | 475.77 (± 214.47)                    |
| 10  | [News for Kids](https://newsforkids.net/)            | 1,619   | 57,079   | 35.26 (± 9.91)                      | 608.63 (± 172.56)                    |
| 11  | [Smithsonian Magazine](https://www.smithsonianmag.com/) | 20      | 1,043    | 52.15 (± 41.44)                     | 1190.25 (± 870.1)                    |
| 12  | [Teaching Kids News](https://teachingkidsnews.com/)  | 1,127   | 37,403   | 33.19 (± 10.05)                     | 636.12 (± 197.06)                    |
| 13  | [Time for Kids](https://www.timeforkids.com/)        | 2,109   | 44,413   | 21.06 (± 18.2)                      | 294.71 (± 291.46)                    |
| 14  | [Twinkl Newsroom](https://www.twinkl.ca/newsroom)    | 876     | 19,408   | 22.16 (± 9.32)                      | 375.22 (± 142.62)                    |
| 15  | [Washington Post (Kids)](https://www.washingtonpost.com/kidspost/) | 1,622   | 48,132   | 29.67 (± 17.08)                     | 573.27 (± 297.04)                    |
| 16  | [Indy Kids](https://indykids.org/)                   | 1,658   | 21,671   | 13.07 (± 14.36)                     | 306.26 (± 324.27)                    |
| 17  | [Kids News](https://www.kidsnews.com.au/)            | 915     | 20,052   | 21.91 (± 31.67)                     | 586.23 (± 606.99)                    |
| 18  | [Kiwi Kids News](https://www.kiwikidsnews.co.nz/)    | 7,163   | 28,936   | 4.04 (± 4.67)                       | 159.21 (± 125.7)                     |
| 19  | [Spaghetti Book Club](https://www.spaghettibookclub.org/) | 12,095  | 168,346  | 13.92 (± 6.11)                      | 227.12 (± 100.97)                    |
| 20  | [Toppsta](https://toppsta.com/)                      | 34,471  | 146,302  | 4.24 (± 2.96)                       | 117.62 (± 81.22)                     |
| 21  | [Simple Wiki](https://simple.wikipedia.org/wiki/Main_Page) | 205K    | 1.924M   | 9.37 (± 17.98)                      | 185.59 (± 406.98)                    |


## Data Diversity & Quantity

- **Data Diversity:**
  - Corpus includes a **variety of genres**: science, sports, history, animals, geography, technology, current events, book reviews, and more.

  - Data collected from **21 sources** across different regions: **USA (4), India (4), Canada (3), Australia (1), UK (1), New Zealand (1)**, and other **global sources (7)**.

- **Data Quantity:**
  - **KidLM** corpus comprises **286,000+** documents, **2.91 million** sentences, and **50.43 million** words resulting in **67.97 million** tokens.

---

## Data Verification and Filtering

### Data Verification

- We manually reviewed the data sources.
- Focused on the **"about"** sections of identified websites.
- Ensured the quality and relevance of each source for inclusion.


### Filtering

#### Quality Filtering

1. Extracted **articles tagged** specifically for children.
2. Identified content labeled as **“kidspost.”**
3. Excluded articles marked as potentially inappropriate (e.g., tagged with **red**).
4. Selected data relevant to specific **grade levels** (K-1, 2-3, 4-5, and 6).


#### Additional Filtering

- **Language Filtering:**
  - Retained only **English-language** texts.
  - Filtered out **code-switched** and **code-mixed** texts.
  - Used [**spacy-langdetect**](https://pypi.org/project/spacy-langdetect/) toolkit for language detection.
    - Kept sentences with a confidence **score of ≥ 0.9** to filter out code-mixed texts.

- **Personal Identifying Information (PII)**
  - **Data Anonymization**: Avoided collecting **author names** to ensure privacy.
  - **Preprocessing**: Removed personal contact details (e.g., emails, phone numbers, Twitter handles) using **regular expressions** from the texts.

---



## Intended use and limitations

Use this corpus to study how training data affects word associations and grade-level language modeling. Source editors and automated filters reduce exposure to inappropriate material, but errors and bias can remain. The corpus emphasizes edited English and is not a representative sample of children’s speech. Review excerpts before presenting them to children.

### Protection of Privacy

We deliberately chose not to collect specific information, such as author names (whether they are children or reporters) and the publication dates of articles. Additionally, we preprocess the data to remove any personal contact details, including email addresses, phone numbers, and Twitter handles, by applying simple regular expressions to the pre-training corpus. As a result, our dataset minimizes the presence of Personal Identifying Information (**PII**). This decision highlights our commitment to prioritizing user privacy.

---

## Licensing Information

Contents of this repository are restricted to only non-commercial research purposes under the [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/).

---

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
