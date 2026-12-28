# Heart Disease Prediction with Python

[Analysis notebook](Heart_Disease_Prediction.ipynb) · [Team dashboard on Streamlit](https://heart-disease-dashboard-eqneafuasvfeyt37k8tsrx.streamlit.app/Prediction) · [Team presentation](docs/team-presentation.pdf) · [Source dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset/data)

**Data Analysis Bootcamp · Team project · June 2026**

Of 1,025 rows in the source file, 723 were exact duplicates. We removed them before splitting the data so identical records would not appear in both training and test sets. The remaining 302 rows contained 13 features and one target label.

## My role

I led the team, sourced the dataset, explored and cleaned the data, calculated descriptive statistics and created the visualizations. I also reviewed the team’s work.

A teammate trained and evaluated the prediction models. Two teammates developed the linked Streamlit dashboard, and another teammate wrote the report. The dashboard runs on Streamlit. This repository links to it and contains the analysis and model training code.

## Exploring the data

The [notebook](Heart_Disease_Prediction.ipynb) preserves the project code and outputs from Colab. The introductory Colab tutorial has been removed.

| Question | Finding |
| --- | --- |
| Were any values missing? | Pandas detected no nulls in the source file. |
| How were the labels distributed? | 164 rows had label 1 (54.3%) and 138 had label 0 (45.7%). |
| How did age vary across groups? | Mean age was 52.6 years for label 1 and 56.6 for label 0. |

The plots show class counts, the age distribution, cholesterol by label and correlations between variables. These comparisons describe this sample only.

## Team model results

Both classifiers used the same 80/20 split with random seed 42.

| Classifier | Correct predictions | Test accuracy |
| --- | ---: | ---: |
| Decision tree | 45 of 61 | 73.77% |
| Random forest (100 trees) | 51 of 61 | 83.61% |

The random forest classified six more test records correctly on this split.

This project is for education only. Use fictional inputs for demonstrations.

## Run the notebook

1. Download the original 1,025-row `heart.csv` from the [Kaggle dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset/data).
2. Place it alongside `Heart_Disease_Prediction.ipynb`, or upload it to the session files in Google Colab.
3. For a local environment, install the dependencies with `python -m pip install -r requirements.txt` and open the notebook in Jupyter.
4. Run the cells in order. After cleaning, compare the result with [cleaned_heart.csv](cleaned_heart.csv), which contains the 302 distinct rows.
