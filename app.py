from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Jaya Jaya Institut - Student Dropout Early Warning",
    page_icon="🎓",
    layout="wide",
)

COURSE_MAP = {
    33: "Biofuel Production Technologies",
    171: "Animation and Multimedia Design",
    8014: "Social Service (Evening)",
    9003: "Agronomy",
    9070: "Communication Design",
    9085: "Veterinary Nursing",
    9119: "Informatics Engineering",
    9130: "Equinculture",
    9147: "Management",
    9238: "Social Service",
    9254: "Tourism",
    9500: "Nursing",
    9556: "Oral Hygiene",
    9670: "Advertising and Marketing Management",
    9773: "Journalism and Communication",
    9853: "Basic Education",
    9991: "Management (Evening)",
}

MARITAL_MAP = {
    1: "Single",
    2: "Married",
    3: "Widower",
    4: "Divorced",
    5: "Facto union",
    6: "Legally separated",
}

APP_MODE_MAP = {
    1: "1st phase - general contingent",
    17: "2nd phase - general contingent",
    18: "3rd phase - general contingent",
    39: "Over 23 years old",
    42: "Transfer",
    43: "Change of course",
    44: "Technological specialization diploma",
    51: "Change of institution/course",
    53: "Short cycle diploma",
}


def add_engineered_features(data: pd.DataFrame) -> pd.DataFrame:
    d = data.copy()
    d["Approval_rate_1st_sem"] = np.where(
        d["Curricular_units_1st_sem_enrolled"] > 0,
        d["Curricular_units_1st_sem_approved"] / d["Curricular_units_1st_sem_enrolled"],
        0.0,
    )
    d["Approval_rate_2nd_sem"] = np.where(
        d["Curricular_units_2nd_sem_enrolled"] > 0,
        d["Curricular_units_2nd_sem_approved"] / d["Curricular_units_2nd_sem_enrolled"],
        0.0,
    )
    d["Total_units_approved"] = (
        d["Curricular_units_1st_sem_approved"] + d["Curricular_units_2nd_sem_approved"]
    )
    d["Avg_grade_sem1_sem2"] = (
        d["Curricular_units_1st_sem_grade"] + d["Curricular_units_2nd_sem_grade"]
    ) / 2.0
    return d


@st.cache_resource
def load_artifact():
    model_path = Path(__file__).parent / "model" / "dropout_model.joblib"
    try:
        art = joblib.load(model_path)
        if art.get("task") == "binary":
            return art
    except Exception:
        pass

    # Fallback if scikit-learn pickle version differs from training env
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import (
        accuracy_score,
        f1_score,
        precision_score,
        recall_score,
        roc_auc_score,
    )
    from sklearn.model_selection import train_test_split

    data_path = Path(__file__).parent / "data.csv"
    df = pd.read_csv(data_path, sep=";")
    df_model = df[df["Status"].isin(["Dropout", "Graduate"])].copy()
    df_model["Target"] = df_model["Status"].map({"Graduate": 0, "Dropout": 1})

    df_feat = add_engineered_features(df_model)
    X = df_feat.drop(columns=["Status", "Target"])
    y = df_feat["Target"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    clf = RandomForestClassifier(
        n_estimators=250,
        max_depth=15,
        min_samples_split=5,
        class_weight=None,
        random_state=42,
        n_jobs=-1,
    )
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    y_proba = clf.predict_proba(X_test)[:, 1]
    return {
        "model": clf,
        "task": "binary",
        "target_mapping": {0: "Graduate", 1: "Dropout"},
        "feature_columns": list(X_train.columns),
        "raw_columns": [c for c in df.columns if c != "Status"],
        "classes": ["Graduate", "Dropout"],
        "test_accuracy": float(accuracy_score(y_test, y_pred)),
        "test_precision": float(precision_score(y_test, y_pred)),
        "test_recall": float(recall_score(y_test, y_pred)),
        "test_f1": float(f1_score(y_test, y_pred)),
        "test_roc_auc": float(roc_auc_score(y_test, y_proba)),
    }


@st.cache_data
def load_reference_data():
    data_path = Path(__file__).parent / "data.csv"
    if data_path.exists():
        return pd.read_csv(data_path, sep=";")
    return None


artifact = load_artifact()
model = artifact["model"]
feature_columns = artifact["feature_columns"]
raw_columns = artifact["raw_columns"]
classes = list(artifact["classes"])
df_ref = load_reference_data()

# Sidebar info
with st.sidebar:
    st.title("🎓 Jaya Jaya Institut")
    st.caption("Student Dropout Early Warning System")
    st.markdown("---")
    st.metric("Test Accuracy", f"{artifact.get('test_accuracy', 0)*100:.1f}%")
    st.metric("F1-Score (Dropout)", f"{artifact.get('test_f1', 0)*100:.1f}%")
    st.metric("ROC-AUC", f"{artifact.get('test_roc_auc', 0)*100:.1f}%")
    st.markdown("---")
    st.info(
        "Aplikasi ini membantu bagian akademik & dosen wali mendeteksi risiko "
        "**Dropout** siswa sedini mungkin berdasarkan profil finansial, demografis, "
        "dan performa akademik semester 1 & 2."
    )

st.title("Student Dropout Prediction & Early Warning System")
st.write(
    "Prediksi potensi status akhir siswa (**Dropout** vs **Graduate**) "
    "untuk mendukung intervensi dini di **Jaya Jaya Institut**."
)

tab1, tab2, tab3 = st.tabs(
    ["🔍 Prediksi Individu", "📂 Prediksi Batch (CSV)", "📊 Insight & Fitur Model"]
)

with tab1:
    st.subheader("Input Data Siswa")
    with st.form("student_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("**Profil & Demografi**")
            course = st.selectbox(
                "Program Studi (Course)",
                options=list(COURSE_MAP.keys()),
                format_func=lambda x: f"{x} - {COURSE_MAP[x]}",
                index=list(COURSE_MAP.keys()).index(9147),
            )
            marital_status = st.selectbox(
                "Status Pernikahan",
                options=list(MARITAL_MAP.keys()),
                format_func=lambda x: MARITAL_MAP[x],
            )
            gender = st.radio(
                "Jenis Kelamin",
                options=[0, 1],
                format_func=lambda x: "Perempuan" if x == 0 else "Laki-laki",
                horizontal=True,
            )
            age = st.number_input("Usia Saat Mendaftar", min_value=17, max_value=70, value=20)
            daytime = st.radio(
                "Waktu Kuliah",
                options=[1, 0],
                format_func=lambda x: "Siang (Daytime)" if x == 1 else "Malam (Evening)",
                horizontal=True,
            )
            app_mode = st.selectbox(
                "Jalur Pendaftaran",
                options=list(APP_MODE_MAP.keys()),
                format_func=lambda x: APP_MODE_MAP[x],
            )
            app_order = st.slider("Urutan Pilihan Prodi (0 = Pertama)", 0, 9, 1)
            displaced = st.checkbox("Mahasiswa Perantau (Displaced)", value=True)
            international = st.checkbox("Mahasiswa Internasional", value=False)
            special_needs = st.checkbox("Berkebutuhan Khusus", value=False)

        with col2:
            st.markdown("**Status Finansial & Pendaftaran**")
            tuition_ok = st.radio(
                "Pembayaran SPP Tepat Waktu?",
                options=[1, 0],
                format_func=lambda x: "Ya (Lancar)" if x == 1 else "Tidak (Menunggak)",
                horizontal=True,
            )
            debtor = st.radio(
                "Memiliki Tunggakan (Debtor)?",
                options=[0, 1],
                format_func=lambda x: "Tidak" if x == 0 else "Ya",
                horizontal=True,
            )
            scholarship = st.radio(
                "Penerima Beasiswa?",
                options=[0, 1],
                format_func=lambda x: "Tidak" if x == 0 else "Ya",
                horizontal=True,
            )
            prev_qual_grade = st.number_input(
                "Nilai Kualifikasi Sebelumnya (0-200)", min_value=0.0, max_value=200.0, value=130.0
            )
            admission_grade = st.number_input(
                "Nilai Ujian Masuk (0-200)", min_value=0.0, max_value=200.0, value=125.0
            )

            st.markdown("**Konteks Makroekonomi**")
            unemp_rate = st.number_input("Unemployment Rate (%)", value=10.8, step=0.1)
            inflation_rate = st.number_input("Inflation Rate (%)", value=1.4, step=0.1)
            gdp = st.number_input("GDP", value=1.74, step=0.05)

        with col3:
            st.markdown("**Performa Akademik Semester 1**")
            cu1_enrolled = st.number_input("MK Diambil (Sem 1)", min_value=0, max_value=30, value=6)
            cu1_eval = st.number_input("Jumlah Evaluasi (Sem 1)", min_value=0, max_value=45, value=6)
            cu1_approved = st.number_input("MK Lulus (Sem 1)", min_value=0, max_value=30, value=5)
            cu1_grade = st.number_input(
                "Rata-rata Nilai Sem 1 (0-20)", min_value=0.0, max_value=20.0, value=12.5, step=0.1
            )

            st.markdown("**Performa Akademik Semester 2**")
            cu2_enrolled = st.number_input("MK Diambil (Sem 2)", min_value=0, max_value=30, value=6)
            cu2_eval = st.number_input("Jumlah Evaluasi (Sem 2)", min_value=0, max_value=45, value=6)
            cu2_approved = st.number_input("MK Lulus (Sem 2)", min_value=0, max_value=30, value=5)
            cu2_grade = st.number_input(
                "Rata-rata Nilai Sem 2 (0-20)", min_value=0.0, max_value=20.0, value=12.5, step=0.1
            )

        submitted = st.form_submit_button("🚀 Prediksi Risiko Dropout", use_container_width=True)

    if submitted:
        # Build base row using median/mode defaults from reference data if available
        if df_ref is not None:
            default_row = df_ref[raw_columns].median(numeric_only=True).to_dict()
        else:
            default_row = {c: 0 for c in raw_columns}

        default_row.update(
            {
                "Marital_status": marital_status,
                "Application_mode": app_mode,
                "Application_order": app_order,
                "Course": course,
                "Daytime_evening_attendance": daytime,
                "Previous_qualification_grade": prev_qual_grade,
                "Admission_grade": admission_grade,
                "Displaced": int(displaced),
                "Educational_special_needs": int(special_needs),
                "Debtor": debtor,
                "Tuition_fees_up_to_date": tuition_ok,
                "Gender": gender,
                "Scholarship_holder": scholarship,
                "Age_at_enrollment": age,
                "International": int(international),
                "Curricular_units_1st_sem_enrolled": cu1_enrolled,
                "Curricular_units_1st_sem_evaluations": cu1_eval,
                "Curricular_units_1st_sem_approved": cu1_approved,
                "Curricular_units_1st_sem_grade": cu1_grade,
                "Curricular_units_2nd_sem_enrolled": cu2_enrolled,
                "Curricular_units_2nd_sem_evaluations": cu2_eval,
                "Curricular_units_2nd_sem_approved": cu2_approved,
                "Curricular_units_2nd_sem_grade": cu2_grade,
                "Unemployment_rate": unemp_rate,
                "Inflation_rate": inflation_rate,
                "GDP": gdp,
            }
        )

        input_df = pd.DataFrame([default_row])[raw_columns]
        input_feat = add_engineered_features(input_df)[feature_columns]

        pred_code = int(model.predict(input_feat)[0])
        pred_status = "Dropout" if pred_code == 1 else "Graduate"
        proba = model.predict_proba(input_feat)[0]
        graduate_prob = float(proba[0]) * 100
        dropout_risk = float(proba[1]) * 100

        st.markdown("---")
        st.subheader("Hasil Prediksi")

        res_c1, res_c2, res_c3 = st.columns(3)
        res_c1.metric("Prediksi Status", pred_status)
        res_c2.metric("Risiko Dropout", f"{dropout_risk:.1f}%")
        res_c3.metric("Peluang Graduate", f"{graduate_prob:.1f}%")

        if pred_status == "Dropout" or dropout_risk >= 50:
            st.error(
                f"⚠️ **Risiko Tinggi Dropout ({dropout_risk:.1f}%)** — Siswa ini disarankan "
                "segera mendapatkan konseling akademik, evaluasi beban studi, dan pengecekan "
                "kendala finansial/pembayaran SPP."
            )
        elif dropout_risk >= 30:
            st.warning(
                f"⚡ **Risiko Sedang ({dropout_risk:.1f}%)** — Perlu pemantauan berkala oleh "
                "dosen wali pada evaluasi mata kuliah semester berjalan."
            )
        else:
            st.success(
                f"✅ **Risiko Rendah ({dropout_risk:.1f}%)** — Siswa berada pada jalur akademik "
                "yang baik menuju kelulusan."
            )

with tab2:
    st.subheader("Prediksi Massal dari File CSV")
    st.write(
        "Unggah file CSV dengan format kolom yang sama seperti dataset `data.csv` "
        "(pemisah `;` atau `,`). Sistem akan menambahkan kolom prediksi dan probabilitas risiko *dropout*."
    )
    uploaded = st.file_uploader("Upload file CSV", type=["csv"])
    if uploaded is not None:
        try:
            batch_df = pd.read_csv(uploaded, sep=None, engine="python")
            missing_cols = [c for c in raw_columns if c not in batch_df.columns]
            if missing_cols:
                st.error(f"Kolom berikut tidak ditemukan di file CSV: {missing_cols}")
            else:
                batch_feat = add_engineered_features(batch_df[raw_columns])[feature_columns]
                pred_codes = model.predict(batch_feat)
                preds = np.where(pred_codes == 1, "Dropout", "Graduate")
                dropout_probas = model.predict_proba(batch_feat)[:, 1]

                result_df = batch_df.copy()
                result_df["Predicted_Status"] = preds
                result_df["Dropout_Probability_%"] = (dropout_probas * 100).round(2)

                high_risk = (result_df["Dropout_Probability_%"] >= 50).sum()
                m1, m2, m3 = st.columns(3)
                m1.metric("Total Siswa Diproses", len(result_df))
                m2.metric("Prediksi Dropout", int((preds == "Dropout").sum()))
                m3.metric("Risiko Tinggi (>=50%)", int(high_risk))

                st.dataframe(
                    result_df.sort_values("Dropout_Probability_%", ascending=False).head(50),
                    use_container_width=True,
                )
                csv_bytes = result_df.to_csv(index=False).encode("utf-8")
                st.download_button(
                    "⬇️ Download Hasil Prediksi (CSV)",
                    data=csv_bytes,
                    file_name="hasil_prediksi_dropout.csv",
                    mime="text/csv",
                )
        except Exception as exc:
            st.error(f"Gagal memproses file: {exc}")

with tab3:
    st.subheader("Top Fitur Penentu Risiko Dropout")
    if hasattr(model, "feature_importances_"):
        imp_df = (
            pd.DataFrame(
                {"Feature": feature_columns, "Importance": model.feature_importances_}
            )
            .sort_values("Importance", ascending=False)
            .head(15)
        )
        st.bar_chart(imp_df.set_index("Feature"))

    if df_ref is not None:
        st.subheader("Ringkasan Distribusi Dataset Jaya Jaya Institut")
        c1, c2 = st.columns(2)
        with c1:
            st.write("**Distribusi Status Aktual**")
            st.bar_chart(df_ref["Status"].value_counts())
        with c2:
            st.write("**Tingkat Dropout Berdasarkan Pembayaran SPP (0=Telat, 1=Tepat Waktu)**")
            ct = pd.crosstab(df_ref["Tuition_fees_up_to_date"], df_ref["Status"], normalize="index") * 100
            st.bar_chart(ct)
