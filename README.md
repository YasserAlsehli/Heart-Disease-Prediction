# Heart Disease Prediction with Python

[Analysis notebook](Heart_Disease_Prediction.ipynb) · [Team dashboard on Streamlit](https://heart-disease-dashboard-eqneafuasvfeyt37k8tsrx.streamlit.app/Prediction) · [Team presentation](docs/team-presentation.pdf) · [Source dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset/data)

**Data Analysis with Python Bootcamp · June 2026**  
A collaboration between the Saudi Digital Academy (الأكاديمية السعودية الرقمية) and نيوتك.

**Yasser Alsehli · Team Lead · Bootcamp Star (نجم المعسكر)**

## Project overview and goal

Our team explored how clinical measurements varied across heart disease labels and compared two models for predicting those labels. We presented the analysis in an interactive Streamlit dashboard. On the same 61 test records, the random forest classified 51 correctly (83.61%) and the decision tree classified 45 correctly (73.77%).

## My role and recognition

I sourced the dataset, explored and cleaned the data, calculated descriptive statistics and created the charts. I also reviewed each teammate’s work across modeling, reporting and dashboard development. I received the **Bootcamp Star (نجم المعسكر)** recognition during the program.

One teammate trained and evaluated the models, two built the Streamlit dashboard and another wrote the report. This repository contains the analysis and model training notebook, the cleaned data and the team presentation. The dashboard is linked above.

## Approach

Of 1,025 rows in the source file, 723 were exact duplicates. We removed them before splitting the data so identical records would not appear in both training and test sets. The remaining 302 rows contained 13 features and one target label.

The [notebook](Heart_Disease_Prediction.ipynb) preserves the project code and outputs from Colab.

| Question | Finding |
| --- | --- |
| Were any values missing? | Pandas detected no nulls in the source file. |
| How were the labels distributed? | 164 rows had label 1 (54.3%) and 138 had label 0 (45.7%). |
| How did age vary across groups? | Mean age was 52.6 years for label 1 and 56.6 for label 0. |

The plots show class counts, the age distribution, cholesterol by label and correlations between variables. These comparisons describe this sample only.

## Results

Both classifiers used the same 80/20 split with random seed 42.

| Classifier | Correct predictions | Test accuracy |
| --- | ---: | ---: |
| Decision tree | 45 of 61 | 73.77% |
| Random forest (100 trees) | 51 of 61 | 83.61% |

The random forest classified six more test records correctly on this split.

## Tools and technologies

- **Python, Pandas and NumPy:** data preparation and analysis.
- **Matplotlib and Seaborn:** charts and data visualization.
- **Scikit-learn:** training and evaluating the classifiers.
- **Streamlit:** the team's interactive dashboard.

## Project scope

This project is for education only. Use fictional inputs for demonstrations.

## Run the notebook

1. Download the original 1,025-row `heart.csv` from the [Kaggle dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset/data).
2. Place it alongside `Heart_Disease_Prediction.ipynb`, or upload it to the session files in Google Colab.
3. For a local environment, install the dependencies with `python -m pip install -r requirements.txt` and open the notebook in Jupyter.
4. Run the cells in order. After cleaning, compare the result with [cleaned_heart.csv](cleaned_heart.csv), which contains the 302 distinct rows.
