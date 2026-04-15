import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from agent import run_agent

st.title("Assistant Financier IA")
st.write("Posez des questions sur vos clients, les actions ou votre portefeuille.")

# Sidebar : Outils et Actions
with st.sidebar:
    st.header("Outils Disponibles")
    from agent import tools
    for t in tools:
        with st.expander(f"{t.name}"):
            st.write(t.description)
            
    st.markdown("---")
    if st.button("Réinitialiser la conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Initialisation de la mémoire conversationnelle dans la session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage de l'historique du chat
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)

# Saisie de l'utilisateur
if user_input := st.chat_input("Votre question :"):
    # Affichage du message utilisateur
    st.chat_message("user").write(user_input)
    
    with st.spinner("L'IA réfléchit..."):
        # On passe l'historique connu à l'agent
        result = run_agent(user_input, chat_history=st.session_state.messages)
        reponse = result['output']
        
    # Affichage de la réponse
    st.chat_message("assistant").write(reponse)
    
    # Stockage dans la session
    st.session_state.messages.append(HumanMessage(content=user_input))
    st.session_state.messages.append(AIMessage(content=reponse))

