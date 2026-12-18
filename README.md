# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech (Jaya Jaya Institut)

## Business Understanding

**Jaya Jaya Institut** merupakan salah satu institusi pendidikan tinggi yang telah berdiri sejak tahun 2000 dan telah mencetak banyak lulusan dengan reputasi yang sangat baik. Namun, di balik pencapaian tersebut, institusi ini menghadapi tantangan serius karena masih banyak mahasiswa yang tidak menyelesaikan pendidikannya hingga lulus (*dropout*). Kondisi ini berdampak langsung terhadap tingkat retensi mahasiswa, efektivitas proses pembelajaran, perencanaan kapasitas program studi, serta reputasi akademik institusi di mata calon mahasiswa dan mitra.

Dari sudut pandang **manajemen institusi, tim akademik, dan tim konseling mahasiswa**, diperlukan pemahaman yang jelas mengenai skala permasalahan, faktor pemicu utama, serta mekanisme pemantauan dan identifikasi dini agar mahasiswa yang mengalami kesulitan dapat segera memperoleh bimbingan khusus sebelum memutuskan berhenti kuliah.

### Permasalahan Bisnis
1. **Akademik & Retensi:** Seberapa besar tingkat *dropout* di Jaya Jaya Institut serta bagaimana sebarannya per program studi?
2. **Akar Penyebab (Finansial, Demografis, & Akademik):** Faktor-faktor apa saja yang paling berkaitan dengan keputusan mahasiswa untuk *dropout*?
3. **Pemantauan Manajemen:** Bagaimana manajemen dan ketua program studi dapat memantau performa akademik serta indikator risiko *dropout* mahasiswa secara berkala dan terstruktur?
4. **Deteksi Dini & Intervensi Konseling:** Bagaimana tim akademik dan tim konseling mahasiswa dapat mengidentifikasi mahasiswa berisiko *dropout* sedini mungkin agar bimbingan khusus dapat diberikan secepat mungkin?

### Cakupan Proyek
1. **Exploratory Data Analysis (EDA) & Agregasi Data:** Melakukan agregasi sistematis berdasarkan kategori (program studi, *gender*, kelompok usia, status pembayaran SPP, status penunggak, penerima beasiswa) dan status mahasiswa (`Dropout`, `Enrolled`, `Graduate`) untuk menjawab pertanyaan bisnis terkait tingkat dan faktor penyebab *dropout*.
2. **Pemodelan Machine Learning:** Memfilter data berstatus akhir (`Dropout = 1` dan `Graduate = 0`) serta memisahkan data `Enrolled` untuk prediksi masa mendatang, melakukan *feature engineering*, membandingkan beberapa algoritma klasifikasi biner, dan melakukan *hyperparameter tuning*.
3. **Pengembangan Prototype Aplikasi (Streamlit):** Membangun aplikasi web interaktif (`app.py`) untuk membantu tim akademik dan konseling memprediksi risiko *dropout* secara individu maupun massal (*batch CSV*) serta menampilkannya di Streamlit Community Cloud.
4. **Business Dashboard & Action Items:** Menyediakan *dashboard* pemantauan performa mahasiswa di Google Looker Studio dan menyusun rekomendasi strategis berbasis data.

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
*Business Dashboard* dibuat menggunakan **Google Looker Studio** untuk membantu manajemen, ketua program studi, dan tim konseling Jaya Jaya Institut memantau performa akademik serta indikator risiko *dropout* secara visual dan interaktif.

- **Link Dashboard (Looker Studio):** https://datastudio.google.com/reporting/23c7c83c-6547-4c45-a736-c37f640dd727

![Jaya Jaya Institut Dashboard](umarfaruqmanek-dashboard.png)

### Rincian KPI Utama & Fungsi Visualisasi
1. **Filter Kontrol Interaktif (Header):**
   - Tersedia 4 filter (*Drop-down list*), yaitu `Course_Name`, `Scholarship_Label`, `Tuition_Fees_Label`, dan `Gender_Label`, sehingga manajemen dapat melakukan penelusuran (*drill-down*) per program studi atau segmen mahasiswa tertentu.
2. **KPI Scorecard (4 Metrik Utama):**
   - **Total Siswa:** `4.424` mahasiswa yang tercatat pada dataset historis.
   - **Total Dropout:** `1.421` mahasiswa yang berhenti sebelum lulus.
   - **Dropout Rate:** `32,12%` dari keseluruhan mahasiswa mengalami *dropout*.
   - **Rata-rata Nilai Sem 1–2:** `9,87` (skala 0–20) sebagai indikator capaian nilai akademik awal secara agregat.
3. **Visualisasi Utama:**
   - **Donut Chart — Proporsi Status Siswa:** Menampilkan komposisi status akhir dan aktif mahasiswa, yaitu `Graduate` (**49,9%**), `Dropout` (**32,1%**), dan `Enrolled` (**17,9%**).
   - **100% Stacked Column Chart — Risiko Dropout per Pembayaran SPP:** Membandingkan proporsi `Graduate`, `Dropout`, dan `Enrolled` antara mahasiswa yang membayar SPP tepat waktu dan yang menunggak.
   - **100% Stacked Column Chart — Pengaruh Beasiswa terhadap Status:** Membandingkan tingkat kelulusan dan *dropout* antara mahasiswa penerima beasiswa dan non-beasiswa.
   - **Horizontal Bar Chart — Top Program Studi dengan Dropout Tertinggi:** Mengurutkan program studi berdasarkan jumlah mahasiswa *dropout* terbanyak, dipimpin oleh *Management (Evening)* (`136`), *Management* (`134`), *Nursing* (`118`), *Journalism and Communication* (`101`), dan *Tourism* (`96`).
   - **Column Chart — Rata-rata Rasio Kelulusan MK per Status:** Membandingkan persentase mata kuliah yang lulus pada Semester 1 dan Semester 2 antarstatus: `Graduate` (**90,32%** Sem 1 & **90,04%** Sem 2), `Enrolled` (**68,98%** Sem 1 & **65,07%** Sem 2), dan `Dropout` (**38,4%** Sem 1 & **29,34%** Sem 2).

### Insight Utama dari Dashboard & Hubungannya dengan Retensi
- **Keterlambatan SPP sebagai Sinyal Bahaya Utama:** Proporsi *dropout* melonjak tajam pada kelompok mahasiswa yang menunggak SPP dibanding yang membayar tepat waktu, sehingga bagian keuangan dan konseling perlu terhubung untuk mendeteksi tunggakan sejak awal semester.
- **Efek Protektif Beasiswa:** Mahasiswa penerima beasiswa menunjukkan proporsi kelulusan yang jauh lebih tinggi dan *dropout* yang jauh lebih rendah dibanding non-beasiswa, menandakan dukungan finansial berdampak langsung pada retensi.
- **Penurunan Rasio Kelulusan MK di Tahun Pertama:** Mahasiswa yang mengalami *dropout* rata-rata hanya meluluskan **38,4%** mata kuliah di Semester 1 dan turun lagi menjadi **29,34%** di Semester 2. Penurunan ini menjadi titik intervensi paling krusial bagi tim akademik untuk menjadwalkan bimbingan belajar sebelum mahasiswa memasuki tahun kedua.

## Menjalankan Sistem Machine Learning
Prototype sistem *machine learning* dibangun menggunakan **Streamlit** (`app.py`) dengan model klasifikasi biner *Random Forest* (`model/dropout_model.joblib`) yang memprediksi potensi **Dropout** vs **Graduate** beserta probabilitas risikonya.

**Menjalankan secara lokal:**
```bash
streamlit run app.py
```

**Link Streamlit Community Cloud:**
- https://submission-belajar-penerapan-data-science-mhj6a64gsyvrfcx5hlo7.streamlit.app/

## Conclusion
Berdasarkan hasil agregasi data di notebook (`notebook.ipynb`), visualisasi pada dashboard Looker Studio, dan evaluasi model *machine learning*, berikut jawaban atas keempat poin pada **Permasalahan Bisnis**:

1. **Jawaban Akademik & Retensi (Tingkat Dropout & Sebaran Prodi):**
   - Dari `4.424` mahasiswa di Jaya Jaya Institut, tingkat *dropout* mencapai **32,12%** (`1.421` mahasiswa), sementara `49,93%` (`2.209` mahasiswa) berhasil lulus (`Graduate`) dan `17,95%` (`794` mahasiswa) masih berstatus aktif (`Enrolled`).
   - Secara jumlah absolut pada dashboard, kasus *dropout* terbanyak terdapat di program studi *Management (Evening)* (`136` mahasiswa), *Management* (`134`), dan *Nursing* (`118`). Namun, secara persentase (*dropout rate*) per prodi dari hasil agregasi notebook, risiko tertinggi berada di *Equinculture* (**55,32%**) dan *Biofuel Production Technologies* (**53,33%**), sedangkan tingkat *dropout* terendah berada di *Nursing* (**15,42%**).

2. **Jawaban Akar Penyebab (Faktor Finansial, Demografis, & Akademik):**
   - **Faktor Finansial:** Ketepatan pembayaran SPP dan status tunggakan menjadi faktor paling dominan. Mahasiswa yang tidak membayar SPP tepat waktu (`Tuition_fees_up_to_date = 0`) memiliki tingkat *dropout* **86,55%** (vs **24,74%** tepat waktu), dan mahasiswa berstatus penunggak (`Debtor = 1`) memiliki tingkat *dropout* **62,05%** (vs **28,33%** non-*debtor*). Sebaliknya, penerima beasiswa (`Scholarship_holder = 1`) hanya memiliki tingkat *dropout* **12,19%** (vs **38,68%** non-beasiswa).
   - **Faktor Akademik Tahun Pertama:** Pada dashboard dan agregasi notebook, mahasiswa *Dropout* hanya memiliki rata-rata rasio kelulusan MK **38,4%** di Semester 1 (rata-rata lulus `2,55` MK, nilai `7,26`) dan **29,34%** di Semester 2 (rata-rata lulus `1,94` MK, nilai `5,90`). Angka ini kontras dengan mahasiswa *Graduate* yang meluluskan **90,32%** MK di Semester 1 (`6,23` MK, nilai `13,43`) dan **90,04%** MK di Semester 2 (`6,18` MK, nilai `13,42`).
   - **Faktor Demografis:** Mahasiswa laki-laki memiliki tingkat *dropout* lebih tinggi (**45,05%**) dibanding perempuan (**25,11%**), dan kelompok usia masuk lebih tua cenderung memiliki risiko *dropout* lebih tinggi (misalnya **52,48%** pada usia 26–35 tahun vs **24,13%** pada usia `<= 20` tahun).

3. **Jawaban Pemantauan Manajemen:**
   - Manajemen dan ketua program studi kini dapat memantau kondisi retensi secara terstruktur melalui dashboard Looker Studio yang menyajikan 4 KPI utama (`4.424` Total Siswa, `1.421` Total Dropout, `32,12%` Dropout Rate, dan `9,87` Rata-rata Nilai Sem 1–2) serta 5 grafik berfilter per program studi, status beasiswa, pembayaran SPP, dan gender.

4. **Jawaban Deteksi Dini & Intervensi Konseling:**
   - Dengan memfilter data historis hanya pada status akhir (`Dropout = 1` dan `Graduate = 0`) serta mengecualikan `Enrolled` dari proses pelatihan, model klasifikasi biner *Random Forest* hasil *hyperparameter tuning* mencapai **Accuracy 92,84%**, **Precision 90,85%**, **Recall 90,85%**, **F1-Score 90,85%**, dan **ROC-AUC 97,28%** pada data uji.
   - Model ini telah diintegrasikan ke prototype Streamlit untuk memindai mahasiswa aktif (`Enrolled`) maupun input mahasiswa baru secara individu atau massal agar tim akademik dan konseling dapat segera melakukan intervensi.

**Ringkasan Profil Mahasiswa Berisiko Dropout Tertinggi:**
Mahasiswa dengan risiko *dropout* tertinggi umumnya memiliki kombinasi: **(1)** menunggak pembayaran SPP (`Tuition_fees_up_to_date = 0`) dan/atau berstatus *debtor*, **(2)** bukan penerima beasiswa, **(3)** rasio kelulusan mata kuliah di Semester 1–2 rendah (di bawah 40%) dengan nilai rata-rata menurun di Semester 2, serta **(4)** masuk pada usia lebih dewasa (> 25 tahun) atau terdaftar pada program studi dengan *dropout rate* tinggi.

### Rekomendasi Action Items
1. **Implementasi Deteksi Dini pada Mahasiswa Aktif (`Enrolled`):** Gunakan prototype Streamlit (`app.py`) secara berkala setiap akhir Semester 1 dan Semester 2 untuk memindai seluruh mahasiswa aktif dan memprioritaskan konseling bagi mahasiswa dengan probabilitas *dropout* >= 50%.
2. **Intervensi Finansial & Skema Cicilan SPP:** Prioritaskan pendampingan finansial, opsi cicilan fleksibel, atau beasiswa darurat bagi mahasiswa yang terdeteksi menunggak SPP (`Tuition_fees_up_to_date = 0`) atau berstatus *debtor* sebelum kendala biaya memicu *dropout*.
3. **Program Mentoring & Remedial Akademik Dini:** Wajibkan sesi bimbingan belajar (*academic coaching*) dan evaluasi beban SKS bagi mahasiswa yang rasio kelulusan mata kuliah Semester 1-nya di bawah 50%.
4. **Pemantauan Rutin Lintas Divisi via Business Dashboard:** Lakukan tinjauan bulanan bersama bagian akademik, keuangan, konseling, dan ketua program studi menggunakan dashboard Looker Studio untuk memantau tren tunggakan SPP, distribusi beasiswa, dan program studi dengan angka *dropout* tinggi seperti *Management (Evening)*, *Management*, dan *Equinculture*.
