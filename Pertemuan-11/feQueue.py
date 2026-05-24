from queue import Queue
from gtts import gTTS
import streamlit as st

# Title
st.title("Visualisasi Antrian di RS dengan GTTS dan Streamlit")

# Inisialisasi session antrian
if 'queue2' not in st.session_state:
    st.session_state.queue2 = Queue()

# Halaman Depan
st.header("Halaman Depan")

pasien = st.text_input("Masukkan Nama Pasien")

if st.button("Tambah Pasien"):
    st.session_state.queue2.put(pasien)

# Menampilkan Antrian
st.header("Antrian Saat Ini")

if not st.session_state.queue2.empty():

    st.write(f"Jumlah Antrian: {st.session_state.queue2.qsize()}")

    # Ambil isi queue
    isi_antrian = list(st.session_state.queue2.queue)

    for i, pasien in enumerate(isi_antrian, start=1):
        st.write(f"Antrian {i}: {pasien}")

# Tombol panggil pasien
if st.button("Panggil Pasien Berikutnya"):

    if not st.session_state.queue2.empty():

        nama_pasien = st.session_state.queue2.get()

        tts = gTTS(
            text=f"Pasien atas nama {nama_pasien}, silakan menuju ruang dokter",
            lang='id'
        )

        tts.save("audio.mp3")

        st.audio("audio.mp3", autoplay=True)

    else:
        st.warning("Antrian kosong")