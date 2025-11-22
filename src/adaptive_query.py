# ============================================================
# /src/adaptive_query.py
# ============================================================


"""
Módulo de adaptación de consultas según el nivel del estudiante.
Permite personalizar las respuestas del asistente RAG.
"""

from enum import Enum
from typing import Optional


class NivelEstudiante(Enum):
    """Niveles de comprensión del estudiante."""
    BASICO = "basico"
    MEDIO = "medio"
    AVANZADO = "avanzado"


def adaptar_pregunta(pregunta: str, nivel: Optional[str] = None) -> str:
    """
    Adapta una pregunta según el nivel del estudiante.
    
    Args:
        pregunta: Pregunta original del estudiante
        nivel: Nivel de comprensión ('basico', 'medio', 'avanzado')
    
    Returns:
        Pregunta adaptada con instrucciones para el modelo
    """
    if not pregunta or not pregunta.strip():
        return pregunta
    
    nivel = (nivel or "medio").lower()
    
    adaptaciones = {
        "basico": "Explica con lenguaje muy sencillo, usando analogías cotidianas y ejemplos simples. Evita jerga técnica.",
        "medio": "Explica de forma clara pero técnica. Puedes usar algunos términos especializados pero define los conceptos clave.",
        "avanzado": "Proporciona una explicación detallada con lenguaje académico. Incluye fundamentos teóricos y referencias técnicas."
    }
    
    instruccion = adaptaciones.get(nivel, adaptaciones["medio"])
    
    return f"{instruccion}\n\nPregunta: {pregunta}"


def obtener_nivel(puntuacion: int) -> NivelEstudiante:
    """
    Determina el nivel del estudiante según una puntuación.
    
    Args:
        puntuacion: Puntuación entre 0 y 100
    
    Returns:
        Nivel del estudiante
    """
    if puntuacion < 40:
        return NivelEstudiante.BASICO
    elif puntuacion < 70:
        return NivelEstudiante.MEDIO
    else:
        return NivelEstudiante.AVANZADO


def generar_prompt_adaptado(pregunta: str, contexto: str, nivel: str = "medio") -> str:
    """
    Genera un prompt adaptado para el modelo de lenguaje.
    
    Args:
        pregunta: Pregunta del estudiante
        contexto: Contexto recuperado del índice
        nivel: Nivel de adaptación
    
    Returns:
        Prompt completo y adaptado
    """
    pregunta_adaptada = adaptar_pregunta(pregunta, nivel)
    
    prompt = f"""Eres un asistente educativo experto y adaptable a diferentes niveles de comprensión.

INSTRUCCIONES DE ADAPTACIÓN:
{pregunta_adaptada}

CONTEXTO DISPONIBLE:
{contexto}

Responde la pregunta del estudiante considerando el nivel indicado.
Sé claro, preciso y educativo en tu respuesta."""
    
    return prompt

