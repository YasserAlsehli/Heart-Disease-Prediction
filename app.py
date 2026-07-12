
import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

@st.cache_data
def load_data():
    return pd.read_csv("cleaned_heart.csv")

@st.cache_resource
def train_model(data):
    X = data.drop(columns=["target"])
    y = data["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=300,
        random_state=42,
        max_depth=6
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    return model, accuracy

df = load_data()
model, model_accuracy = train_model(df)

st.sidebar.title("❤️ Heart Disease")
page = st.sidebar.radio(
    "اختر الصفحة",
    ["الرئيسية", "استكشاف البيانات", "تحليل البيانات", "التنبؤ"]
)

st.sidebar.divider()
st.sidebar.metric("دقة النموذج", f"{model_accuracy:.2%}")
st.sidebar.caption("Random Forest Classifier")

if page == "الرئيسية":
    st.title("❤️ Heart Disease Prediction")
    st.write(
        "واجهة تفاعلية لتحليل بيانات مرضى القلب والتنبؤ باحتمالية الإصابة "
        "بأمراض القلب باستخدام نموذج Random Forest."
    )

    total_patients = len(df)
    disease_cases = int(df["target"].sum())
    healthy_cases = total_patients - disease_cases
    risk_rate = disease_cases / total_patients

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("إجمالي المرضى", total_patients)
    col2.metric("حالات مصابة", disease_cases)
    col3.metric("حالات سليمة", healthy_cases)
    col4.metric("نسبة الإصابة", f"{risk_rate:.1%}")

    st.subheader("توزيع الحالات")
    target_counts = (
        df["target"]
        .map({0: "غير مصاب", 1: "مصاب"})
        .value_counts()
        .reset_index()
    )
    target_counts.columns = ["الحالة", "العدد"]

    fig = px.pie(
        target_counts,
        names="الحالة",
        values="العدد",
        hole=0.45
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "استكشاف البيانات":
    st.title("🔎 استكشاف البيانات")

    col1, col2 = st.columns(2)

    with col1:
        age_min, age_max = int(df["age"].min()), int(df["age"].max())
        selected_age = st.slider(
            "العمر",
            min_value=age_min,
            max_value=age_max,
            value=(age_min, age_max)
        )

    with col2:
        selected_gender = st.multiselect(
            "الجنس",
            options=[0, 1],
            default=[0, 1],
            format_func=lambda x: "أنثى" if x == 0 else "ذكر"
        )

    filtered_df = df[
        (df["age"].between(selected_age[0], selected_age[1])) &
        (df["sex"].isin(selected_gender))
    ]

    col1, col2, col3 = st.columns(3)
    col1.metric("عدد السجلات", len(filtered_df))
    col2.metric("متوسط العمر", f"{filtered_df['age'].mean():.1f}" if len(filtered_df) else "0")
    col3.metric(
        "نسبة الإصابة",
        f"{filtered_df['target'].mean():.1%}" if len(filtered_df) else "0%"
    )

    st.dataframe(filtered_df, use_container_width=True, hide_index=True)

    csv = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "تحميل البيانات المفلترة",
        data=csv,
        file_name="filtered_heart_data.csv",
        mime="text/csv"
    )

elif page == "تحليل البيانات":
    st.title("📊 تحليل البيانات")

    tab1, tab2, tab3 = st.tabs(
        ["توزيع الأعمار", "المقارنات", "الارتباط"]
    )

    with tab1:
        fig = px.histogram(
            df,
            x="age",
            color=df["target"].map({0: "غير مصاب", 1: "مصاب"}),
            nbins=20,
            barmode="overlay",
            labels={"color": "الحالة", "age": "العمر"}
        )
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        selected_feature = st.selectbox(
            "اختر المتغير",
            ["trestbps", "chol", "thalach", "oldpeak"]
        )

        plot_df = df.copy()
        plot_df["الحالة"] = plot_df["target"].map(
            {0: "غير مصاب", 1: "مصاب"}
        )

        fig = px.box(
            plot_df,
            x="الحالة",
            y=selected_feature,
            points="outliers"
        )
        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        corr = df.corr(numeric_only=True)
        fig = px.imshow(
            corr,
            text_auto=".2f",
            aspect="auto",
            color_continuous_scale="RdBu_r"
        )
        st.plotly_chart(fig, use_container_width=True)

elif page == "التنبؤ":
    st.title("🤖 التنبؤ بأمراض القلب")
    st.info(
        "هذه النتيجة تعليمية ولا تُعد تشخيصًا طبيًا. "
        "يجب الرجوع إلى مختص صحي."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input("العمر", 18, 100, 50)
        sex = st.selectbox(
            "الجنس",
            [0, 1],
            format_func=lambda x: "أنثى" if x == 0 else "ذكر"
        )
        cp = st.selectbox(
            "نوع ألم الصدر",
            [0, 1, 2, 3],
            format_func=lambda x: {
                0: "ألم غير نمطي/بدون أعراض",
                1: "ذبحة صدرية غير نمطية",
                2: "ألم غير ذبحي",
                3: "ذبحة صدرية نمطية"
            }[x]
        )
        trestbps = st.number_input(
            "ضغط الدم أثناء الراحة",
            80, 220, 130
        )
        chol = st.number_input(
            "مستوى الكوليسترول",
            100, 600, 240
        )

    with col2:
        fbs = st.selectbox(
            "سكر صائم أعلى من 120",
            [0, 1],
            format_func=lambda x: "لا" if x == 0 else "نعم"
        )
        restecg = st.selectbox(
            "نتيجة تخطيط القلب",
            [0, 1, 2]
        )
        thalach = st.number_input(
            "أعلى معدل نبض",
            60, 220, 150
        )
        exang = st.selectbox(
            "ذبحة ناتجة عن التمارين",
            [0, 1],
            format_func=lambda x: "لا" if x == 0 else "نعم"
        )
        oldpeak = st.number_input(
            "انخفاض ST",
            0.0, 7.0, 1.0, step=0.1
        )

    with col3:
        slope = st.selectbox(
            "ميل مقطع ST",
            [0, 1, 2]
        )
        ca = st.selectbox(
            "عدد الأوعية الرئيسية",
            [0, 1, 2, 3, 4]
        )
        thal = st.selectbox(
            "نتيجة فحص الثلاسيميا",
            [0, 1, 2, 3]
        )

    input_data = pd.DataFrame([{
        "age": age,
        "sex": sex,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }])

    if st.button("إجراء التنبؤ", type="primary", use_container_width=True):
        prediction = int(model.predict(input_data)[0])
        probability = model.predict_proba(input_data)[0]
        confidence = float(probability[prediction])

        st.divider()

        if prediction == 1:
            st.error("النتيجة: توجد احتمالية للإصابة بأمراض القلب")
        else:
            st.success("النتيجة: لا توجد مؤشرات قوية على الإصابة")

        st.metric("درجة ثقة النموذج", f"{confidence:.1%}")
