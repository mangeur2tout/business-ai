
import streamlit as st

st.set_page_config(page_title="Business AI", page_icon="🍽️")

st.title("🍽️ Business AI")
st.subheader("Ton assistant pour restaurant")
st.write("Bonjour ! Comment puis-je t'aider ?")

if "messages" not in st.session_state:
    st.session_state.messages = []

def repondre(question):
    q = question.lower()

    if "bonjour" in q or "salut" in q:
        return "Bonjour ! Bienvenue chez Business AI."
    elif "menu" in q or "plat" in q:
        return "Voici notre menu : Burger 14 €, Pizza 12 €, Salade 13 €."
    elif "horaire" in q or "ouvert" in q:
        return "Nous sommes ouverts du lundi au samedi, de 11h30 à 22h."
    elif "réservation" in q or "réserver" in q:
        return "Pour réserver, contactez directement le restaurant."
    elif "adresse" in q:
        return "Nous sommes situés au 12 rue de Paris."
    elif "merci" in q:
        return "Avec plaisir !"
    else:
        return "Je ne connais pas encore cette réponse. Essaie : menu, horaires, adresse ou réservation."

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Écris ton message ici...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    answer = repondre(question)
    st.session_state.messages.append({"role": "assistant", "content": answer})

    with st.chat_message("assistant"):
        st.write(answer)
