"""Regla fija para decidir si un proyecto es de IA. Nadie evalúa proyecto por proyecto.

Usa el criterio de la OCDE para proyectos con fondos públicos (Yamashita y otros, 2021):
un proyecto es de IA si menciona al menos un término central, que solo puede referirse a IA,
o al menos dos conceptos ambiguos distintos, que también se usan en otras áreas.
La lista de términos en español e inglés es de este repositorio, no de la OCDE. En datos/terminos_ia.csv
está el respaldo de cada uno.
"""
import re
import unicodedata


def normalizar(texto):
    """Mayúsculas, sin tildes ni signos, con un espacio a cada lado."""
    texto = unicodedata.normalize("NFD", str(texto))
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn").upper()
    return " " + re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9 ]", " ", texto)).strip() + " "


# Términos centrales: basta uno. "LLM" solo no está, porque también es un magíster en derecho
CENTRALES = {
    "inteligencia artificial": r"INTELIGENCIA ARTIFICIAL|ARTIFICIAL ?IN ?TELL?IGENCE|COMPUTATIONAL INTELLIGENCE|INTELIGENCIA COMPUTACIONAL",
    "aprendizaje automatico": r"MACHINE LEARNING|APRENDIZAJE AUTOMATICO|APRENDIZAJE AUTOMATIZADO|APRENDIZAJE DE MAQUINA|DEEP LEARNING|REINFORCEMENT LEARNING|APRENDIZAJE POR REFUERZO|FEDERATED LEARNING| RANDOM FORESTS? |SUPPORT VECTOR MACHINE|MAQUINAS? DE SOPORTE VECTORIAL| XGBOOST ",
    "redes neuronales artificiales": r"(?:ARTIFICIAL|DEEP|CONVOLUTIONAL|RECURRENT|GRAPH|PHYSICS INFORMED) (?:NEURAL|NEURONAL) NET ?WORK|RED(?:ES)? NEURONAL(?:ES)? (?:ARTIFICIAL|CONVOLUCIONAL|PROFUNDA|RECURRENTE)",
    "vision por computador": r"VISION ARTIFICIAL|ARTIFICIAL VISION|MACHINE VISION|COMPUTER VISION|VISION POR COMPUTADORA?|VISION COMPUTACIONAL",
    "lenguaje": r"NATURAL LANGUAGE PROCESSING|PROCESAMIENTO DEL? LENGUAJE NATURAL|LARGE LANGUAGE MODEL| LLMS |MODELOS? LLM |MODELOS? (?:GRANDES? )?DE LENGUAJE|PROTEIN LANGUAGE MODEL",
    "ia generativa": r"GENERATIVE AI |GENERATIVE ARTIFICIAL| IA GENERATIVA|CHATGPT",
}
# La sigla IA cuenta como central, salvo en astronomía: "Ia" también es un tipo de supernova
SIGLA = r" IA | AI "
NO_SIGLA = r" SN IA | TYPE IA | TIPO IA |SUPERNOVA"

# Conceptos ambiguos: se necesitan dos distintos
AMBIGUOS = {
    "redes neuronales": r"NEURAL NETWORK|NEURONAL NETWORK|RED(?:ES)? NEURONAL",
    "aprendizaje profundo": r"APRENDIZAJE PROFUNDO",
    "aprendizaje por transferencia": r"TRANSFER LEARNING|APRENDIZAJE POR TRANSFERENCIA",
    "reconocimiento de patrones": r"RECONOCIMIENTO DE PATRONES|PATTERN RECOGNITION|RECONOCIMIENTO (?:FACIAL|DE VOZ|DE IMAGENES)|(?:FACE|FACIAL|SPEECH|IMAGE) RECOGNITION",
    "modelos predictivos": r"MODELOS? PREDICTIVOS?|PREDICTIVE MODEL",
    "asistentes conversacionales": r"CHAT ?BOT|ASISTENTES? VIRTUAL|CONVERSATIONAL AGENT|VIRTUAL ASSISTANT",
    "sistemas inteligentes": r"SISTEMAS? INTELIGENTES?|INTELLIGENT SYSTEM|AGENTES? INTELIGENTES?",
    "mineria de texto": r"MINERIA DE TEXTO|TEXT MINING|SENTIMENT ANALYSIS|ANALISIS DE SENTIMIENTO",
    "modelos de lenguaje": r"LANGUAGE MODEL",
}


# Ciencia de datos no es lo mismo que IA. Solo se usa para contar carreras
DATOS = (r"CIENCIAS? DE DATOS|DATA SCIENCE|BIG DATA|(?:ANALISIS|ANALISTA|ANALITICA|INGENIERIA|MINERIA) DE DATOS|"
         r"DATA ANALYTICS|DATA MINING|DATA ENGINEER|BUSINESS ANALYTICS")


# Términos propios: no están entre los ejemplos de la OCDE ni en la lista de AI Watch (Comisión Europea, 2020)
PROPIOS = (r"(?:GRAPH|PHYSICS INFORMED) (?=NEURAL|NEURONAL)|MACHINE VISION|COMPUTATIONAL INTELLIGENCE|INTELIGENCIA COMPUTACIONAL|FEDERATED LEARNING| RANDOM FORESTS? | XGBOOST |CHATGPT|"
           r"(?:LARGE |PROTEIN )?LANGUAGE MODEL| LLMS |MODELOS? LLM |MODELOS? (?:GRANDES? )?DE LENGUAJE|"
           r"RECONOCIMIENTO DE IMAGENES|IMAGE RECOGNITION|MODELOS? PREDICTIVOS?|PREDICTIVE MODEL|"
           r"SISTEMAS? INTELIGENTES?|INTELLIGENT SYSTEM|ASISTENTES? VIRTUAL|CONVERSATIONAL AGENT|VIRTUAL ASSISTANT")


def clasificar(titulo, claves="", solo_respaldados=False):
    """Devuelve si el proyecto es de IA y qué términos lo explican."""
    texto = normalizar(titulo) + ";" + normalizar(claves)
    if solo_respaldados:
        texto = re.sub(PROPIOS, " # ", texto)
    centrales = [k for k, patron in CENTRALES.items() if re.search(patron, texto)]
    if re.search(SIGLA, texto) and not re.search(NO_SIGLA, texto):
        centrales.append("sigla IA")
    ambiguos = [k for k, patron in AMBIGUOS.items() if re.search(patron, texto)]
    return bool(centrales) or len(ambiguos) >= 2, "; ".join(centrales), "; ".join(ambiguos)
