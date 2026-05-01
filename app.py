import streamlit as st
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Sayfa ayarları
st.set_page_config(page_title="🎬 Film Öneri Sistemi", layout="centered")

# Veriyi yükle (cache ile hızlandır)
@st.cache_data
def veri_yukle():
    ratings = pd.read_csv('data/u.data', sep='\t',
                          names=['user_id', 'movie_id', 'rating', 'timestamp'])
    movies = pd.read_csv('data/u.item', sep='|', encoding='latin-1',
                         names=['movie_id', 'title'] + [f'col_{i}' for i in range(22)],
                         usecols=['movie_id', 'title'])
    df = ratings.merge(movies, on='movie_id')
    movie_matrix = df.pivot_table(index='user_id', columns='title', values='rating').fillna(0)
    return movie_matrix

movie_matrix = veri_yukle()
film_matrix = movie_matrix.T
similarity_df = pd.DataFrame(cosine_similarity(film_matrix),
                              index=film_matrix.index, columns=film_matrix.index)

# Başlık
st.title("🎬 Film Öneri Sistemi")
st.markdown("Bir film seç, benzer filmleri keşfet!")

# Film seçimi
film_listesi = sorted(film_matrix.index.tolist())
secilen_film = st.selectbox("🎥 Film seç:", film_listesi)

kac_oneri = st.slider("Kaç öneri gösterilsin?", 3, 10, 5)

if st.button("Öneri Getir"):
    benzer = similarity_df[secilen_film].sort_values(ascending=False)[1:kac_oneri+1]
    st.subheader(f"'{secilen_film}' izlediysen:")
    for i, (film, skor) in enumerate(benzer.items(), 1):
        st.write(f"**{i}.** {film} — benzerlik: `{skor:.2f}`")