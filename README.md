# 🎬 Film Öneri Sistemi

MovieLens 100K veri seti kullanılarak geliştirilmiş film öneri uygulaması.

## 🚀 Özellikler

- **İçerik tabanlı filtreleme** — Film benzerliğine göre öneri
- **Collaborative filtering** — Benzer kullanıcı zevkine göre öneri
- **Streamlit arayüzü** — İnteraktif web uygulaması

## 🛠 Kullanılan Teknolojiler

- Python, Pandas, NumPy
- Scikit-learn (Cosine Similarity)
- Streamlit

## 📊 Veri Seti

- 943 kullanıcı, 1682 film, 100.000 puanlama
- Kaynak: [MovieLens 100K](https://grouplens.org/datasets/movielens/100k/)

## ▶️ Çalıştırma

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 💡 Nasıl Çalışır?

Cosine similarity ile filmler arası benzerlik hesaplanır.
Aynı filmleri izleyen kullanıcı profilleri karşılaştırılarak öneri üretilir.
