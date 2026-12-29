# Heart Disease Prediction with Python

<div dir="rtl"><strong>التنبؤ بأمراض القلب باستخدام بايثون</strong></div>

**[Team dashboard · لوحة الفريق](https://heart-disease-dashboard-eqneafuasvfeyt37k8tsrx.streamlit.app/Prediction)** · [Notebook · دفتر التحليل](Heart_Disease_Prediction.ipynb) · [Slides · العرض](docs/team-presentation.pdf) · [Data · البيانات](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset/data)

Python · Pandas · Scikit-learn · Streamlit

---

<details>
<summary><strong>🇬🇧 English — Click to expand</strong></summary>

<div dir="ltr">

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

- **Python, Pandas and NumPy** — data preparation and analysis.
- **Matplotlib and Seaborn** — charts and data visualization.
- **Scikit-learn** — training and evaluating the classifiers.
- **Streamlit** — the team's interactive dashboard.

## Project scope

This project is for education only. Use fictional inputs for demonstrations.

## Run the notebook

1. Download the original 1,025-row `heart.csv` from the [Kaggle dataset](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset/data).
2. Place it alongside `Heart_Disease_Prediction.ipynb`, or upload it to the session files in Google Colab.
3. For a local environment, install the dependencies with `python -m pip install -r requirements.txt` and open the notebook in Jupyter.
4. Run the cells in order. After cleaning, compare the result with [cleaned_heart.csv](cleaned_heart.csv), which contains the 302 distinct rows.

</div>

</details>

<details>
<summary><strong>🇸🇦 العربية — اضغط لاستعراض التفاصيل</strong></summary>

<div dir="rtl">

**معسكر تحليل البيانات باستخدام بايثون · يونيو 2026**

بالتعاون بين الأكاديمية السعودية الرقمية ونيوتك.

**ياسر السهلي · قائد الفريق · نجم المعسكر**

## نبذة عن المشروع

درسنا اختلاف القياسات السريرية بين فئتي البيانات وقارنّا قدرة نموذجين على التنبؤ بالفئة المسجلة لكل حالة. عرضنا النتائج في لوحة تفاعلية باستخدام Streamlit. من أصل 61 سجلًا في الاختبار، صنّف نموذج الغابة العشوائية 51 سجلًا بشكل صحيح، مقابل 45 لشجرة القرار.

## دوري في المشروع والتكريم

تولّيت قيادة الفريق وجمع البيانات واستكشافها وتنظيفها، وحساب الإحصاءات الوصفية وتصميم الرسوم البيانية. وراجعت أعمال الفريق في النمذجة وإعداد التقرير وتطوير اللوحة. حصلت خلال البرنامج على لقب **نجم المعسكر**.

تولّى أحد أعضاء الفريق تدريب النموذجين وتقييمهما، وطوّرت زميلتان لوحة Streamlit، وأعدّ عضو آخر التقرير. يضم المستودع دفتر التحليل وتدريب النماذج والبيانات المنظّفة وعرض الفريق، ورابط اللوحة متاح أعلى الصفحة.

## منهجية العمل

وجدنا 723 صفًا مكررًا بالكامل من أصل 1,025 صفًا. حذفنا التكرارات قبل التقسيم لتجنّب ظهور السجل نفسه في بيانات التدريب والاختبار. تبقّى 302 سجل، في كل منها 13 متغيّرًا وفئة مستهدفة.

يحفظ [دفتر التحليل](Heart_Disease_Prediction.ipynb) الكود ومخرجات التشغيل في Google Colab.

| السؤال | النتيجة |
| --- | --- |
| هل توجد قيم مفقودة؟ | لم يرصد Pandas قيمًا مفقودة في الملف الأصلي. |
| كيف توزّعت الفئتان؟ | 164 سجلًا للفئة 1 (54.3%) و138 سجلًا للفئة 0 (45.7%). |
| كيف اختلف العمر بين الفئتين؟ | بلغ متوسط العمر 52.6 سنة للفئة 1 و56.6 سنة للفئة 0. |

توضّح الرسوم عدد السجلات في كل فئة وتوزيع الأعمار والكوليسترول حسب الفئة والارتباطات بين المتغيّرات. تقتصر المقارنات على هذه العيّنة.

## النتائج

استخدمنا التقسيم نفسه للنموذجين، بنسبة 80% للتدريب و20% للاختبار، وثبّتنا البذرة العشوائية عند 42.

| النموذج | التنبؤات الصحيحة | دقة الاختبار |
| --- | ---: | ---: |
| شجرة القرار | 45 من 61 | 73.77% |
| الغابة العشوائية (100 شجرة) | 51 من 61 | 83.61% |

صنّفت الغابة العشوائية ستة سجلات إضافية بشكل صحيح في هذا الاختبار.

## الأدوات والتقنيات

- استخدمنا Python وPandas وNumPy لتجهيز البيانات وتحليلها.
- صمّمنا الرسوم باستخدام Matplotlib وSeaborn.
- درّبنا النموذجين وقيّمناهما باستخدام Scikit-learn.
- بنى الفريق اللوحة التفاعلية باستخدام Streamlit.

## نطاق الاستخدام

هذا مشروع تعليمي فقط. استخدم بيانات افتراضية عند تجربة اللوحة.

## تشغيل دفتر التحليل

1. حمّل ملف `heart.csv` الأصلي الذي يضم 1,025 صفًا من [Kaggle](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset/data).
2. ضع الملف بجانب `Heart_Disease_Prediction.ipynb` أو ارفعه إلى ملفات الجلسة في Google Colab.
3. للتشغيل محليًا، ثبّت المتطلبات بالأمر `python -m pip install -r requirements.txt`، ثم افتح الدفتر في Jupyter.
4. شغّل الخلايا بالترتيب وقارن الناتج بملف [البيانات المنظّفة](cleaned_heart.csv) الذي يحتوي على 302 سجل فريد.

</div>

</details>
