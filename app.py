import streamlit as st
import pandas as pd

# Configuration de la page
st.set_page_config(page_title="Quiz Économie - Chapitre 4", layout="wide")

# Initialisation du stockage des réponses (en mémoire pour la session)
if 'results' not in st.session_state:
    st.session_state.results = []

st.title("🎓 Quiz : Développement Durable & RSE")
st.write("Répondez aux questions sur votre smartphone.")

# --- INTERFACE ÉLÈVE ---
with st.form("quiz_form"):
    nom_eleve = st.text_input("Votre Nom et Prénom :")
    
    q1 = st.radio(
        "1. Quand une ressource renouvelable est-elle inépuisable ?",
        ["Si elle est extraite en masse", "Si prélèvement < régénération", "Si c'est du pétrole", "Si c'est industriel"]
    )
    
    q2 = st.radio(
        "2. Définition du développement durable (Brundtland) :",
        ["Croissance illimitée", "Besoins actuels sans compromettre le futur", "Interdiction d'industrie", "Économie linéaire"]
    )

    q3 = st.radio(
        "3. Objectif de l'économie circulaire :",
        ["Extraire plus", "Plus de déchets", "Recycler et réutiliser", "Usage unique"]
    )

    q4 = st.radio(
        "4. Que signifie le modèle C-to-C ?",
        ["Entreprise vers salarié", "Particulier vers particulier (ex: Airbnb)", "État vers citoyen", "Bourse de valeurs"]
    )

    q5 = st.radio(
        "5. Mesure sacs plastiques au Luxembourg :",
        ["Gratuité obligatoire", "Interdiction totale", "Fin de la gratuité (usage unique)", "Remplacement par du pétrole"]
    )

    submitted = st.form_submit_button("Envoyer mes réponses")
    
    if submitted:
        if nom_eleve:
            # Enregistrement des données
            reponse = {
                "Élève": nom_eleve,
                "Q1": q1, "Q2": q2, "Q3": q3, "Q4": q4, "Q5": q5
            }
            st.session_state.results.append(reponse)
            st.success("Tes réponses ont été envoyées à l'enseignant !")
        else:
            st.error("N'oublie pas d'entrer ton nom !")

# --- INTERFACE ENSEIGNANT (Masquée par défaut ou en bas de page) ---
st.markdown("---")
with st.expander("📊 Tableau de bord Enseignant (Résultats)"):
    if st.session_state.results:
        df = pd.DataFrame(st.session_state.results)
        st.write(df)
        
        # Option pour télécharger les résultats en CSV
        csv = df.to_csv(index=False).encode('utf-16')
        st.download_button("Télécharger les résultats (Excel/CSV)", data=csv, file_name="resultats_quiz.csv")
    else:
        st.info("En attente des réponses des élèves...")