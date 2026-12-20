
import streamlit as st

st.set_page_config(
    page_title="MAISON PEINTURE",
    page_icon="🎨",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f7f5f0;
}
h1, h2, h3 {
    color: #263b35;
}
.hero {
    background: #263b35;
    color: white;
    padding: 55px 25px;
    border-radius: 15px;
    text-align: center;
}
.hero h1 {
    color: white;
    font-size: 45px;
}
.info {
    background: white;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>MAISON PEINTURE</h1>
<h3 style="color:#e8c99a;">Votre maison, notre savoir-faire</h3>
<p>Peinture intérieure et extérieure à Savigny-sur-Orge et alentours.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.header("Bienvenue chez MAISON PEINTURE")
st.write("""
Nous vous accompagnons dans vos projets de peinture et de rénovation
pour embellir et rafraîchir votre maison.
""")

st.header("🎨 Nos services")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Peinture intérieure")
    st.write("Salons, chambres, cuisines, murs et plafonds.")

with col2:
    st.subheader("Peinture extérieure")
    st.write("Façades, murs extérieurs et volets.")

st.subheader("Rénovation et préparation")
st.write("""
- Rafraîchissement des surfaces
- Rebouchage des imperfections
- Préparation des murs
- Travaux de finition
""")

st.header("🖼️ Nos réalisations")
st.info("Photo 1 : ................................")
st.info("Photo 2 : ................................")
st.info("Photo 3 : ................................")

st.header("📍 Notre zone d'intervention")
st.write("Ville principale : Savigny-sur-Orge")
st.write("Autres villes : ................................")

st.header("📞 Nos coordonnées")

st.write("Nom du responsable : ................................")
st.write("Téléphone : ................................")
st.write("E-mail : ................................")
st.write("Adresse : ................................")
st.write("Horaires : ................................")

st.header("📝 Demander un devis")

with st.form("devis"):
    nom = st.text_input("Nom et prénom")
    telephone = st.text_input("Téléphone")
    adresse = st.text_input("Adresse du chantier")
    travaux = st.selectbox(
        "Type de travaux",
        ["Peinture intérieure", "Peinture extérieure",
         "Rénovation", "Autre"]
    )
    surface = st.text_input("Surface à peindre")
    description = st.text_area("Description du projet")
    date = st.text_input("Date souhaitée")

    envoyer = st.form_submit_button("Préparer ma demande")

    if envoyer:
        if nom and telephone:
            st.success("Votre demande de démonstration a été remplie !")
            st.write("Attention : ce formulaire de test n'envoie pas encore de message.")
        else:
            st.warning("Veuillez remplir votre nom et votre téléphone.")

st.divider()
st.caption("© MAISON PEINTURE — Site de démonstration")
