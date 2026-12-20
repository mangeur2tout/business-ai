
import streamlit as st

st.set_page_config(
    page_title="Business AI - Peinture",
    page_icon="🎨"
)

st.title("🎨 Business AI")
st.subheader("Votre assistant peinture maison")
st.write(
    "Bonjour ! Nous proposons des services de peinture "
    "intérieure et extérieure. Comment pouvons-nous vous aider ?"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

def repondre(question):
    q = question.lower()

    if any(m in q for m in ["bonjour", "salut", "hello"]):
        return "Bonjour ! Bienvenue chez notre service de peinture. Que souhaitez-vous peindre ?"

    elif any(m in q for m in ["intérieur", "interieur", "chambre", "salon"]):
        return "Nous réalisons la peinture intérieure : salons, chambres, cuisines, couloirs et autres pièces."

    elif any(m in q for m in ["extérieur", "exterieur", "façade", "facade"]):
        return "Nous proposons la peinture extérieure : façades, murs et autres surfaces adaptées."

    elif any(m in q for m in ["prix", "tarif", "coût", "cout", "devis"]):
        return "Le prix dépend de la surface, de l'état des murs et du type de peinture. Donnez-nous ces informations pour préparer une demande de devis."

    elif any(m in q for m in ["rendez-vous", "rendez vous", "disponible"]):
        return "Pour demander un rendez-vous, indiquez votre ville et vos disponibilités."

    elif any(m in q for m in ["contact", "téléphone", "telephone"]):
        return "Nos coordonnées seront ajoutées ici prochainement."

    elif any(m in q for m in ["merci"]):
        return "Avec plaisir ! À bientôt."

    else:
        return "Je peux vous renseigner sur la peinture intérieure, extérieure, les devis et les rendez-vous. Que souhaitez-vous savoir ?"

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Écrivez votre question ici...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    answer = repondre(question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)

with st.sidebar:
    st.title("🎨 Nos services")
    st.write("- Peinture intérieure")
    st.write("- Peinture extérieure")
    st.write("- Demandes de devis")
    st.write("- Rendez-vous")
