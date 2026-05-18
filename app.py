import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Para Mi Esposa ❤️",
    page_icon="💖",
    layout="centered"
)

# Estilos personalizados
st.markdown(
    """
    <style>
    .main {
        background: linear-gradient(to bottom, #ffe6f0, #fff5f8);
    }
    h1 {
        text-align: center;
        color: #ff2e63;
        font-size: 50px;
    }
    h2 {
        color: #d63384;
        text-align: center;
    }
    .mensaje {
        background-color: white;
        padding: 20px;
        border-radius: 20px;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        font-size: 20px;
        color: #444;
        text-align: center;
        margin-top: 20px;
    }
    .footer {
        text-align: center;
        margin-top: 40px;
        color: gray;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Título principal
st.markdown("<h1>💖Para Ti Mi Amor💖</h1>", unsafe_allow_html=True)

st.subheader("🎥Nuestro recuerdo❤️")
video_file = open("LINDO_RECUERDO.mp4", "rb")
video_bytes = video_file.read()

st.video(video_bytes)
st.markdown(
    """
    <style>
    video {
        width: 400px !important;
        height: 300px !important;
        border-radius: 20px;
    }
    </style>
    """,
      unsafe_allow_html=True
)
# Mensaje romántico
st.markdown(
    """
    <div class='mensaje'>
    ✨Desde que llegaste a mi vida todo se volvió más bonito✨<br><br>
    💕Gracias por cada sonrisa, cada abrazo y cada momento compartido💕<br><br>
    ❤️🌍Eres mi lugar favorito en el mundo🌍❤️
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

# Contador de amor
fecha_inicio = datetime(2022, 10, 12)
hoy = datetime.now()
dias = (hoy - fecha_inicio).days

st.markdown(f"<h2>💞 Hemos compartido {dias} días juntos 💞</h2>", unsafe_allow_html=True)

# Frases románticas
frases = [
    "✨Tú haces que mis días sean especiales✨.",
    "🌹Tu sonrisa ilumina incluso mis peores momentos🌹.",
    "💖Contigo todo tiene más sentido💖.",
    "🌍Si tuviera que elegir otra vez, siempre te elegiría a ti🌍.",
    "💕Eres mi casualidad favorita💕."
]

st.subheader("💌Mensaje sorpresa💌")

if st.button("❤️Presiona aquí❤️"):
    import random

    st.success(random.choice(frases))

    st.markdown(
        """
        <div style='text-align:center; font-size:60px;'>
        🌷 🌷 🌷 🌷 🌷
        </div>
        """,
        unsafe_allow_html=True
    )

# Música sugerida
st.subheader("🎶Nuestra vibra🎶")
st.markdown(
    """
  <iframe width="100%" height="315"
    src="https://www.youtube.com/embed/sO6p408yMy0"
    title="YouTube video player"
    frameborder="0"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
    allowfullscreen>
    </iframe>
    """,
    unsafe_allow_html=True
)

# Carta final
st.markdown(
    """
    <div class='mensaje'>
    ❤️Mi amor❤️<br><br>
    No importa cuántos días pasen,
    siempre voy a agradecer tenerte conmigo🥺.
    Eres una persona increíble y quiero seguir creando recuerdos contigo🥰.
    <br><br>
    Mi amor ❤️

A veces pienso en todo lo que hemos vivido desde que estamos juntos y me di cuenta de algo muy bonito: contigo aprendí que el amor no solo se dice, también se siente en los pequeños momentos. En cada mirada, en cada risa, en cada vez que apareces y haces que mi día mejore con tu bella sonrisa.

Gracias por quedarte, por apoyarme incluso cuando las cosas no son fáciles y por hacerme sentir acompañado de una forma que nunca había vivido. Eres esa persona con la que puedo ser yo mismo, con la que quiero compartir mis sueños, mis metas y también mis días simples.

No sé qué nos espere más adelante, pero sí sé que mientras estés conmigo, todo sera lindo.🌷❤️

Te amo muchísimo, Mi Cielo💖

    💕Te amo muchísimo💕
    """,
    unsafe_allow_html=True
)

st.balloons()

st.markdown(
    "<div class='footer'>💖Hecho con mucho amor💖</div>",
    unsafe_allow_html=True
)

