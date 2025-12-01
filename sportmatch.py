import streamlit as st
import google.generativeai as genai
import time

# --- CONFIGURACIÓN ---
st.set_page_config(page_title="SportMatch", page_icon="⚽", layout="wide")

# ⚠️⚠️⚠️ IMPORTANTE: PEGA TU API KEY AQUÍ ABAJO ⚠️⚠️⚠️
API_KEY = st.secrets["GOOGLE_API_KEY"]

# Configuración de Gemini
try:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-pro')
except:
    pass # Manejamos el error más adelante si falla

# --- DATOS DE EJEMPLO (Simulando tu base de datos) ---
if 'partidos' not in st.session_state:
    st.session_state.partidos = [
        {"id": 1, "deporte": "Fútbol", "titulo": "Pichanga en Surco - 7v7", "lugar": "El Derby, Surco", "hora": "20:00", "precio": 15, "jugadores": 10, "falta": 14},
        {"id": 2, "deporte": "Basket", "titulo": "Basket callejero", "lugar": "Campo de Marte", "hora": "18:00", "precio": 0, "jugadores": 3, "falta": 6},
        {"id": 3, "deporte": "Voley", "titulo": "Voley Mixto Relax", "lugar": "San Borja", "hora": "19:30", "precio": 10, "jugadores": 11, "falta": 12}
    ]

canchas = [
    {"nombre": "DeporPlaza", "distrito": "San Miguel", "rating": "⭐ 4.8", "img": "https://via.placeholder.com/300x150.png?text=Cancha+Sintetica"},
    {"nombre": "El Golazo", "distrito": "Miraflores", "rating": "⭐ 4.5", "img": "https://via.placeholder.com/300x150.png?text=Techada"},
]

# --- ESTILOS VISUALES (CSS) ---
st.markdown("""
    <style>
    /* Botones anchos */
    .stButton>button { width: 100%; border-radius: 10px; font-weight: bold; }
    
    /* Estilo de la tarjeta blanca */
    .card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 15px;
        border-left: 5px solid #ff4b4b;
        color: black !important; /* <<< ESTA LÍNEA ARREGLA EL COLOR DEL TEXTO */
    }
    
    /* Etiquetas rojas de deporte */
    .sport-tag {
        background-color: #ff4b4b;
        color: white !important; /* Aseguramos texto blanco en la etiqueta roja */
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: bold;
    }
    
    /* Títulos dentro de la tarjeta */
    .card h3 {
        color: black !important;
        margin-top: 10px;
    }
    
    /* Texto normal dentro de la tarjeta */
    .card p, .card small {
        color: #555 !important; /* Un gris oscuro para detalles */
    }
    </style>
""", unsafe_allow_html=True)

# --- BARRA LATERAL (MENÚ) ---
st.sidebar.title("🏆 SportMatch")
menu = st.sidebar.radio("Navegación", ["⚽ Buscar Partidos", "🏟️ Canchas", "🤖 El Profe (IA)"])
st.sidebar.markdown("---")
st.sidebar.info("Proyecto Universitario 2024")

# ==========================================
# 1. VISTA: BUSCAR PARTIDOS
# ==========================================
if menu == "⚽ Buscar Partidos":
    st.title("Partidos Disponibles")
    st.write("Únete a una pichanga o crea la tuya.")
    
    # Botón para crear (Simulado con un expander)
    with st.expander("➕ Crear nuevo partido"):
        with st.form("crear_partido"):
            col1, col2 = st.columns(2)
            nuevo_titulo = col1.text_input("Título del partido")
            nuevo_deporte = col2.selectbox("Deporte", ["Fútbol", "Basket", "Voley"])
            nuevo_lugar = st.text_input("Lugar")
            enviar = st.form_submit_button("Publicar Partido")
            if enviar:
                st.success("¡Partido creado exitosamente!")
                time.sleep(1)
                st.rerun()

    # Mostrar lista de partidos
    for p in st.session_state.partidos:
        # Diseño tipo Tarjeta
        with st.container():
            st.markdown(f"""
            <div class="card">
                <span class="sport-tag">{p['deporte']}</span>
                <h3>{p['titulo']}</h3>
                <p>📍 {p['lugar']} | ⏰ {p['hora']} | 💰 S/ {p['precio']}</p>
                <progress value="{p['jugadores']}" max="{p['falta']}" style="width:100%"></progress>
                <small>{p['jugadores']} de {p['falta']} jugadores unidos</small>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Unirse al partido #{p['id']}", key=p['id']):
                st.balloons()
                st.success(f"¡Te has unido a {p['titulo']}!")

# ==========================================
# 2. VISTA: CANCHAS
# ==========================================
elif menu == "🏟️ Canchas":
    st.title("Canchas Recomendadas")
    
    col1, col2 = st.columns(2)
    
    # Cancha 1
    with col1:
        st.image(canchas[0]["img"], use_container_width=True)
        st.subheader(canchas[0]["nombre"])
        st.write(f"📍 {canchas[0]['distrito']} | {canchas[0]['rating']}")
        st.button("Reservar DeporPlaza")

    # Cancha 2
    with col2:
        st.image(canchas[1]["img"], use_container_width=True)
        st.subheader(canchas[1]["nombre"])
        st.write(f"📍 {canchas[1]['distrito']} | {canchas[1]['rating']}")
        st.button("Reservar El Golazo")

# ==========================================
# 3. VISTA: EL PROFE (IA)
# ==========================================
elif menu == "🤖 El Profe (IA)":
    st.title("El Profe Virtual 🧠")
    st.write("Pregúntame sobre tácticas, reglas o nombres para tu equipo.")

    # Inicializar historial del chat
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Mostrar mensajes anteriores
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Caja de texto para el usuario
    if prompt := st.chat_input("Ej: Dame un nombre para mi equipo de fútbol..."):
        # 1. Guardar y mostrar mensaje del usuario
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 2. Generar respuesta con Gemini
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            try:
                full_response = model.generate_content(prompt).text
                message_placeholder.markdown(full_response)
                
                # 3. Guardar respuesta de la IA
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:

                st.error("Error conectando con el cerebro de Google. Revisa tu API KEY.")
