# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech (Jaya Jaya Institut)

## Business Understanding

**Jaya Jaya Institut** merupakan salah satu institusi pendidikan tinggi yang telah berdiri sejak tahun 2000 dan telah mencetak banyak lulusan dengan reputasi yang sangat baik. Namun, institusi ini menghadapi tantangan serius karena masih banyak siswa yang tidak menyelesaikan pendidikannya hingga lulus (*dropout*). Tingginya angka *dropout* ini berdampak negatif terhadap tingkat retensi mahasiswa, efisiensi operasional, serta reputasi akademik institusi.

Untuk mengatasi hal tersebut, Jaya Jaya Institut membutuhkan sistem berbasis data untuk mendeteksi sedini mungkin siswa yang berisiko mengalami *dropout* agar pihak akademik dan dosen wali dapat memberikan bimbingan khusus secara tepat waktu.

### Permasalahan Bisnis
1. Tingginya angka *dropout* siswa di Jaya Jaya Institut (mencapai **32,1%** atau 1.421 dari 4.424 siswa pada dataset historis).
2. Belum tersedianya sistem deteksi dini (*early warning system*) berbasis *machine learning* untuk memprediksi risiko *dropout* masing-masing siswa.
3. Belum adanya *business dashboard* yang memudahkan manajemen dalam memantau faktor-faktor utama penyebab *dropout* (akademik, finansial, dan demografis).

### Cakupan Proyek
1. **Exploratory Data Analysis (EDA):** Menganalisis 4.424 data historis siswa (`data.csv`) untuk memahami pola dan faktor penentu *dropout*, *enrolled*, dan *graduate*.
2. **Pemodelan Machine Learning:** Melakukan *feature engineering* (rasio kelulusan mata kuliah dan rata-rata nilai semester 1–2), membandingkan beberapa algoritma klasifikasi (*Logistic Regression*, *Random Forest*, *Gradient Boosting*, *HistGradientBoosting*), serta melakukan *hyperparameter tuning* untuk menghasilkan model terbaik.
3. **Pengembangan Prototype Aplikasi (Streamlit):** Membangun aplikasi web interaktif (`app.py`) untuk prediksi individu maupun prediksi massal (*batch CSV*) serta menampilkannya di Streamlit Community Cloud.
4. **Business Dashboard & Action Items:** Menyediakan *dashboard* pemantauan performa siswa dan menyusun rekomendasi strategis berbasis data.

### Persiapan

**Sumber data:** [Students' Performance Dataset (Dicoding / UCI ML Repository)](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/README.md) (`data.csv`, 4.424 baris dan 37 kolom).

**Setup environment:**
```bash
# 1. Buat virtual environment (opsional, disarankan)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau: venv\Scripts\activate  # Windows

# 2. Install seluruh dependensi
pip install -r requirements.txt
```

## Business Dashboard
*Business Dashboard* dibuat untuk membantu pihak manajemen dan dosen wali Jaya Jaya Institut memantau performa siswa serta mengidentifikasi faktor risiko utama *dropout* secara visual (distribusi status siswa, tingkat *dropout* berdasarkan ketepatan pembayaran SPP, status penunggak/*debtor*, penerima beasiswa, serta performa akademik semester 1 & 2).

- **Link / Akses Dashboard:** `[Sertakan link Looker Studio / Tableau Public Anda di sini, atau gunakan Metabase]`
- **Kredensial Metabase (jika menggunakan Metabase & `metabase.db.mv.db`):**
  - Email: `root@mail.com`
  - Password: `root123`
- **Screenshot Dashboard:** Dilampirkan pada berkas `username_dicoding-dashboard.png` (ganti `username_dicoding` dengan ID Dicoding Anda).

> **Catatan:** Jalankan perintah berikut untuk mengekspor database Metabase jika menggunakan Docker container bernama `metabase`:
> ```bash
> docker cp metabase:/metabase.db/metabase.db.mv.db ./
> ```

## Menjalankan Sistem Machine Learning
Prototype sistem *machine learning* dibangun menggunakan **Streamlit** (`app.py`) dengan model *Random Forest* (`model/dropout_model.joblib`) yang mendukung prediksi individu maupun prediksi massal via unggah CSV.

**Menjalankan secara lokal:**
```bash
streamlit run app.py
```

**Link Streamlit Community Cloud:**
- `[Sertakan link aplikasi Streamlit Community Cloud Anda di sini setelah deploy]`

## Conclusion
Berdasarkan hasil analisis data (*EDA*) dan pemodelan *machine learning* pada 4.424 data siswa Jaya Jaya Institut, diperoleh kesimpulan utama sebagai berikut:
1. **Tingkat Dropout Tinggi:** Sebanyak **32,1%** (1.421 siswa) mengalami *dropout*, **49,9%** (2.209 siswa) lulus (*graduate*), dan **17,9%** (794 siswa) masih berstatus *enrolled*.
2. **Faktor Finansial Sangat Berpengaruh:**
   - Siswa yang **tidak membayar SPP tepat waktu** (`Tuition_fees_up_to_date = 0`) memiliki tingkat *dropout* sebesar **86,6%**, jauh lebih tinggi dibanding siswa yang membayar tepat waktu (**24,7%**).
   - Siswa berstatus **penunggak** (`Debtor = 1`) memiliki tingkat *dropout* **62,0%** (vs **28,3%** non-*debtor*).
   - Siswa **penerima beasiswa** (`Scholarship_holder = 1`) memiliki tingkat kelulusan **76,0%** dengan tingkat *dropout* hanya **12,2%** (vs **38,7%** non-beasiswa).
3. **Faktor Akademik Tahun Pertama:** Rasio kelulusan mata kuliah dan nilai rata-rata pada semester 1 dan semester 2 merupakan indikator terkuat dalam membedakan siswa yang akan *graduate* dan *dropout*.
4. **Kinerja Model:** Model *Random Forest* hasil *hyperparameter tuning* (`class_weight='balanced'`, `max_depth=15`, `n_estimators=350`) mencapai **Test Accuracy 77,06%**, **F1-Weighted 76,71%**, dan **ROC-AUC (OvR) 90,57%**, sehingga layak digunakan sebagai *Early Warning System*.

### Rekomendasi Action Items
1. **Implementasi Early Warning System di Akhir Semester 1 & 2:** Gunakan aplikasi prediksi (`app.py`) secara rutin setiap akhir semester untuk memindai seluruh mahasiswa aktif dan menandai siswa dengan probabilitas *dropout* ≥ 50% agar segera ditindaklanjuti dosen wali.
2. **Intervensi Finansial & Skema Cicilan SPP:** Prioritaskan pendampingan finansial, opsi cicilan fleksibel, atau program beasiswa darurat bagi siswa yang terdeteksi terlambat membayar SPP (`Tuition_fees_up_to_date = 0`) atau berstatus *debtor* sebelum masalah biaya memicu *dropout*.
3. **Program Mentoring & Remedial Akademik Dini:** Wajibkan sesi bimbingan belajar atau *academic coaching* bagi siswa yang rasio kelulusan mata kuliah semester 1-nya di bawah 50% atau memiliki nilai rata-rata di bawah standar kelulusan.
4. **Pemantauan Rutin via Business Dashboard:** Lakukan tinjauan bulanan bersama bagian akademik, keuangan, dan ketua program studi menggunakan *dashboard* untuk memantau tren tunggakan SPP, penerima beasiswa, dan tingkat kelulusan per program studi.
