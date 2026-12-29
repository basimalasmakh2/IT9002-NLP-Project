# Sorting Arabic News Articles into Sections

Individual project for IT9002 Natural Language Processing, Bahrain Polytechnic.
**Student:** Basim Alasmakh (202603624)

I train models that read an Arabic news article and choose its newspaper section: Culture, Finance, Medical, Politics, Religion, Sports or Tech. The articles come from the AlKhaleej part of the SANAD dataset (45,483 articles after cleaning).

## Main results

All models are tested on the same 4,550 articles.

| Model | Macro-F1 | Errors | Training time |
|---|---|---|---|
| Majority baseline | 0.036 | 3,900 | none |
| TF-IDF + Logistic Regression | 0.978 | 102 | 1.6 min, CPU |
| TF-IDF + Linear SVM | 0.980 | 93 | 0.8 min, CPU |
| **AraBERT, fine-tuned** | **0.987** | **58** | 46 min, T4 GPU |
| Qwen2.5-7B, zero-shot prompt | 0.855 | 654 | none |

- **AraBERT learned a shortcut.** On another newspaper (AlArabiya) it finds only 14% of the Medical articles. When I add "Dubai: AlKhaleej" in Arabic to the start of the same articles, it finds 96%.
- **Topic modelling finds similar themes without labels.** With 10 LDA topics, 90% of the test articles have a main topic that matches their section.
- **Arabic training carries over to English.** XLM-RoBERTa, trained only on the Arabic articles, reaches a macro-F1 of 0.801 on English BBC news.

## Notebooks

| Notebook | What it does | Runtime | Time |
|---|---|---|---|
| [202603624_Task1.ipynb](notebooks/202603624_Task1.ipynb) | Data preparation, TF-IDF models, AraBERT, comparison, error analysis, tests on other newspapers, limitations | T4 GPU | about 30 min |
| [202603624_LLM.ipynb](notebooks/202603624_LLM.ipynb) | Task 1 with a prompted LLM (Qwen2.5-7B-Instruct) | T4 GPU | about 10 min |
| [202603624_Task2.ipynb](notebooks/202603624_Task2.ipynb) | Task 2 (Option D): topic modelling with LDA | CPU | about 10 min |
| [202603624_Extension.ipynb](notebooks/202603624_Extension.ipynb) | Part F (extra challenging work): trained on Arabic, tested on English | T4 GPU | about 5 min |
| [202603624_Demo.ipynb](notebooks/202603624_Demo.ipynb) | The trained models on a few sample articles, used in the demo video | T4 GPU | about 10 min |

## How to run

1. Open a notebook in Google Colab and choose the runtime from the table.
2. Choose **Runtime > Run all**.

The setup cell downloads the data, my trained models and my saved results, so nothing has to be trained again and no Google sign-in for Drive is needed. To train again, set `RETRAIN = True` (or `RERUN_LLM = True`) in the setup cell. Use a new session for each notebook.

The data and the model weights are not in this repository. `scripts/pack_files.py` is the script I used to make the download files.

## Data and models

- **SANAD** (Einea, Elnagar & Al Debsi, 2019), CC BY 4.0: https://data.mendeley.com/datasets/57zpx667y9
- **BBC News** (Greene & Cunningham, 2006), used only for the English test and for one English SVM to compare with. The BBC owns the copyright of the articles: https://huggingface.co/datasets/SetFit/bbc-news
- **AraBERT:** https://huggingface.co/aubmindlab/bert-base-arabertv02
- **XLM-RoBERTa:** https://huggingface.co/FacebookAI/xlm-roberta-base
- **Qwen2.5-7B-Instruct:** https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
