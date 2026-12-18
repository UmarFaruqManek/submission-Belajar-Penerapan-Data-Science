# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech (Jaya Jaya Institut)

## Business Understanding

**Jaya Jaya Institut** merupakan salah satu institusi pendidikan tinggi yang telah berdiri sejak tahun 2000 dan telah mencetak banyak lulusan dengan reputasi yang sangat baik. Namun, institusi ini menghadapi tantangan serius karena masih banyak siswa yang tidak menyelesaikan pendidikannya hingga lulus (*dropout*). Tingginya angka *dropout* ini berdampak negatif terhadap tingkat retensi mahasiswa, efisiensi operasional, serta reputasi akademik institusi.

Untuk mengatasi hal tersebut, Jaya Jaya Institut membutuhkan sistem berbasis data untuk mendeteksi sedini mungkin siswa yang berpotensi mengalami *dropout* agar pihak akademik dan dosen wali dapat memberikan bimbingan khusus secara tepat waktu.

### Permasalahan Bisnis
1. Tingginya angka siswa yang tidak menyelesaikan pendidikan (*dropout*) di Jaya Jaya Institut sehingga berdampak pada reputasi dan efektivitas pembelajaran institusi.
2. Belum tersedianya sistem deteksi dini (*early warning system*) berbasis *machine learning* untuk memprediksi potensi *dropout* masing-masing siswa sebelum terlambat.
3. Belum adanya *business dashboard* yang memudahkan manajemen dalam memantau performa akademik serta faktor-faktor utama yang berkaitan dengan risiko *dropout*.

### Cakupan Proyek
1. **Exploratory Data Analysis (EDA) & Agregasi Data:** Melakukan agregasi sistematis berdasarkan kategori (program studi, *gender*, kelompok usia, status pembayaran SPP, status penunggak, penerima beasiswa) dan status mahasiswa (`Dropout`, `Enrolled`, `Graduate`) untuk memahami pola penyebab *dropout*.
2. **Pemodelan Machine Learning:** Memfilter data berstatus akhir (`Dropout = 1` dan `Graduate = 0`) serta memisahkan data `Enrolled` untuk prediksi masa mendatang, melakukan *feature engineering*, membandingkan beberapa algoritma klasifikasi biner, dan melakukan *hyperparameter tuning*.
3. **Pengembangan Prototype Aplikasi (Streamlit):** Membangun aplikasi web interaktif (`app.py`) untuk prediksi risiko *dropout* secara individu maupun massal (*batch CSV*) serta menampilkannya di Streamlit Community Cloud.
4. **Business Dashboard & Action Items:** Menyediakan *dashboard* pemantauan performa siswa di Google Looker Studio dan menyusun rekomendasi strategis berbasis data.

### Persiapan

**Sumber data:** [Students' Performance Dataset (Dicoding / UCI ML Repository)](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/README.md) (`data.csv`).

**Setup environment:**
- **Versi Python:** `Python 3.11.9`
```bash
# 1. Pastikan Python 3.11.9 telah terpasang
python --version

# 2. Buat virtual environment (disarankan)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau: venv\Scripts\activate  # Windows

# 3. Install seluruh dependensi
pip install -r requirements.txt
```

## Business Dashboard
*Business Dashboard* dibuat menggunakan **Google Looker Studio** untuk membantu pihak manajemen dan dosen wali Jaya Jaya Institut memantau performa siswa serta mengidentifikasi faktor risiko utama *dropout* secara visual (proporsi status siswa, tingkat *dropout* berdasarkan ketepatan pembayaran SPP, penerima beasiswa, program studi dengan *dropout* tertinggi, serta rasio kelulusan mata kuliah semester 1 & 2).

- **Link Dashboard (Looker Studio):** https://datastudio.google.com/reporting/23c7c83c-6547-4c45-a736-c37f640dd727
- **Screenshot Dashboard:** Dilampirkan pada berkas `umarfaruqmanek-dashboard.png`.

## Menjalankan Sistem Machine Learning
Prototype sistem *machine learning* dibangun menggunakan **Streamlit** (`app.py`) dengan model klasifikasi biner *Random Forest* (`model/dropout_model.joblib`) yang memprediksi potensi **Dropout** vs **Graduate** beserta probabilitas risikonya.

**Menjalankan secara lokal:**
```bash
streamlit run app.py
```

**Link Streamlit Community Cloud:**
- https://submission-belajar-penerapan-data-science-mhj6a64gsyvrfcx5hlo7.streamlit.app/

## Conclusion
Berdasarkan hasil agregasi data, visualisasi, dan pemodelan *machine learning* pada 4.424 data historis siswa Jaya Jaya Institut, diperoleh kesimpulan utama sebagai berikut:
1. **Proporsi Status Siswa:** Sebanyak **32,12% (1.421 siswa)** mengalami *dropout*, **49,93% (2.209 siswa)** lulus (*graduate*), dan **17,95% (794 siswa)** masih berstatus aktif (*enrolled*).
2. **Temuan Agregasi Faktor Risiko Utama:**
   - **Finansial:** Siswa yang tidak membayar SPP tepat waktu (`Tuition_fees_up_to_date = 0`) memiliki tingkat *dropout* sebesar **86,55%** (vs **24,74%** tepat waktu), dan status penunggak (`Debtor = 1`) memiliki tingkat *dropout* **62,05%** (vs **28,33%** non-*debtor*). Sebaliknya, penerima beasiswa (`Scholarship_holder = 1`) memiliki tingkat *dropout* terendah sebesar **12,19%**.
   - **Performa Akademik:** Siswa *Dropout* rata-rata hanya meluluskan **2,55 MK** (nilai **7,26**) di Semester 1 dan **1,94 MK** (nilai **5,90**) di Semester 2, jauh tertinggal dibanding siswa *Graduate* yang meluluskan **6,23 MK** (nilai **13,43**) di Semester 1 dan **6,18 MK** (nilai **13,42**) di Semester 2.
   - **Program Studi & Demografi:** Program studi *Equinculture* (**55,32%**) dan *Biofuel Production Technologies* (**53,33%**) mencatat tingkat *dropout* tertinggi, sedangkan *Nursing* (**15,42%**) terendah. Tingkat *dropout* juga lebih tinggi pada mahasiswa laki-laki (**45,05%** vs perempuan **25,11%**) serta kelompok usia masuk yang lebih tua.
3. **Kinerja Model Klasifikasi Biner (`Dropout` vs `Graduate`):** Dengan mengecualikan data `Enrolled` dari proses pelatihan dan menggunakan target biner (`1 = Dropout`, `0 = Graduate`), model *Random Forest* hasil *hyperparameter tuning* mencapai performa yang sangat baik pada data uji: **Accuracy 92,84%**, **Precision 90,85%**, **Recall 90,85%**, **F1-Score 90,85%**, dan **ROC-AUC 97,28%**. Model ini juga telah diuji untuk memprediksi risiko *dropout* pada 794 siswa berstatus `Enrolled`.

### Rekomendasi Action Items
1. **Implementasi Early Warning System pada Siswa Aktif (`Enrolled`):** Gunakan prototype Streamlit (`app.py`) secara berkala setiap akhir semester 1 & 2 untuk memindai seluruh siswa aktif (`Enrolled`) dan menandai siswa dengan probabilitas *dropout* >= 50% agar segera ditindaklanjuti oleh dosen wali.
2. **Intervensi Finansial & Skema Cicilan SPP:** Prioritaskan pendampingan finansial, opsi cicilan fleksibel, atau program beasiswa darurat bagi siswa yang terdeteksi menunggak SPP (`Tuition_fees_up_to_date = 0`) atau berstatus *debtor*.
3. **Program Mentoring & Remedial Akademik Dini:** Wajibkan sesi bimbingan belajar atau *academic coaching* bagi siswa yang rasio kelulusan mata kuliah semester 1-nya di bawah 50% atau memiliki nilai rata-rata di bawah standar kelulusan.
4. **Pemantauan Rutin via Business Dashboard:** Lakukan tinjauan bulanan bersama bagian akademik, keuangan, dan ketua program studi menggunakan dashboard Looker Studio untuk memantau tren tunggakan SPP, penerima beasiswa, dan tingkat kelulusan per program studi.
