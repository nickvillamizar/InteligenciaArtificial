# ============================================================
# /frontend/app.py (Gradio REAL)
# ============================================================


#!/usr/bin/env python3
"""
Frontend Gradio - Asistente Educativo RAG
Laboratorio 8: Exploración de Plataformas de IA
"""

import os
import sys
import gradio as gr
from dotenv import load_dotenv
import google.generativeai as genai
from llama_index.core import StorageContext, load_index_from_storage
import logging
from pathlib import Path
from typing import Tuple
import time

# Configurar logging profesional
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Cargar variables de entorno
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
INDEX_PATH = os.getenv("INDEX_PATH", "index_data")

# Verificar configuración
if not API_KEY:
    logger.error("❌ GEMINI_API_KEY no configurada en .env")
    print("⚠️  Por favor, configura GEMINI_API_KEY en tu archivo .env")
    sys.exit(1)

# Inicializar componentes globales
try:
    # Configurar Gemini
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-pro")
    logger.info("✅ Google Gemini configurado correctamente")
    
    # Verificar índice LLaMaIndex
    index_path = Path(INDEX_PATH)
    if not index_path.exists():
        logger.error(f"❌ Índice no encontrado en {INDEX_PATH}")
        print(f"⚠️  Por favor, ejecuta: python src/load_embeddings.py")
        sys.exit(1)
    
    # Cargar índice
    storage = StorageContext.from_defaults(persist_dir=INDEX_PATH)
    index = load_index_from_storage(storage)
    query_engine = index.as_query_engine(similarity_top_k=3)
    logger.info(f"✅ Índice LLaMaIndex cargado desde {INDEX_PATH}")
    
except Exception as e:
    logger.error(f"❌ Error al inicializar el sistema: {str(e)}")
    print(f"⚠️  Error de inicialización: {str(e)}")
    sys.exit(1)


def responder(pregunta: str, estudiante_nombre: str = "Estudiante") -> str:
    """
    Genera respuesta basada en RAG (Retrieval Augmented Generation).
    
    Pipeline:
    1. LLaMaIndex: Recupera documentos similares
    2. Google Gemini: Genera respuesta contextualizada
    
    Args:
        pregunta: Pregunta del usuario
        estudiante_nombre: Nombre del estudiante (opcional)
    
    Returns:
        Respuesta generada por Gemini basada en documentos
    
    Raises:
        ValueError: Si la pregunta está vacía
    """
    
    # Validación
    if not pregunta or not pregunta.strip():
        return "⚠️ Por favor, escribe una pregunta válida."
    
    logger.info(f"👤 Pregunta de {estudiante_nombre}: {pregunta[:50]}...")
    
    try:
        inicio = time.time()
        
        # PASO 1: Recuperación (LLaMaIndex)
        logger.debug("🔍 Recuperando documentos relevantes...")
        retrieved_response = query_engine.query(pregunta)
        contexto = str(retrieved_response)
        
        logger.info(f"✅ Documentos recuperados ({time.time() - inicio:.2f}s)")
        
        # PASO 2: Generación (Google Gemini)
        logger.debug("🤖 Generando respuesta con Gemini...")
        
        prompt = f"""Eres un asistente educativo experto, amable y claro.
Tu rol es ayudar a estudiantes a entender conceptos.

CONTEXTO DE DOCUMENTOS:
{contexto}

PREGUNTA DEL ESTUDIANTE:
{pregunta}

INSTRUCCIONES:
- Basa tu respuesta en el contexto proporcionado
- Sé claro y evita jerga innecesaria
- Proporciona ejemplos cuando sea posible
- Si el contexto no contiene información relevante, indícalo
- Responde de manera educativa y constructiva

RESPUESTA:"""
        
        response = model.generate_content(prompt)
        
        if response and response.text:
            tiempo_total = time.time() - inicio
            logger.info(f"✅ Respuesta generada en {tiempo_total:.2f}s")
            return response.text
        else:
            logger.warning("⚠️ Gemini no generó respuesta")
            return "⚠️ No se pudo generar una respuesta válida. Intenta reformular tu pregunta."
    
    except Exception as e:
        logger.error(f"❌ Error al procesar pregunta: {str(e)}", exc_info=True)
        return f"❌ Error del sistema: {str(e)}"


# Crear interfaz Gradio profesional
with gr.Blocks(
    title="Asistente Educativo RAG - Laboratorio 8",
    theme=gr.themes.Soft(),
    css="""
    .header-gradient { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
    .response-box { border-left: 4px solid #667eea; padding: 15px; }
    """
) as demo:
    
    # Header
    gr.Markdown("""
    # 🤖 Asistente Educativo Inteligente
    ### Laboratorio 8: Exploración de Plataformas de IA
    
    **Sistema RAG integrado con:**
    - 🔍 **LLaMaIndex** para recuperación de documentos
    - 🤖 **Google Gemini** para generación inteligente
    - 📊 **Análisis de datos** para personalización
    """)
    
    with gr.Row():
        with gr.Column(scale=2):
            gr.Markdown("### 📝 Formulario de Consulta")
            
            pregunta_input = gr.Textbox(
                label="Tu Pregunta",
                placeholder="Escribe tu pregunta educativa aquí...",
                lines=4,
                info="Sé específico para obtener mejores respuestas"
            )
            
            estudiante_input = gr.Textbox(
                label="Nombre del Estudiante (Opcional)",
                placeholder="Tu nombre...",
                value="Estudiante"
            )
            
            submit_btn = gr.Button(
                "🔍 Obtener Respuesta",
                variant="primary",
                size="lg"
            )
        
        with gr.Column(scale=2):
            gr.Markdown("### 💡 Respuesta del Sistema")
            
            respuesta_output = gr.Textbox(
                label="Respuesta",
                lines=10,
                interactive=False,
                show_copy_button=True
            )
    
    # Información adicional
    with gr.Row():
        with gr.Column():
            gr.Markdown("""
            #### ℹ️ Información del Sistema
            
            **¿Cómo funciona?**
            
            1. Tu pregunta se envía al sistema
            2. LLaMaIndex recupera documentos relevantes
            3. Google Gemini genera una respuesta contextualizada
            4. Se devuelve la respuesta educativa personalizada
            
            **Documentos indexados:** 12 archivos  
            **Modelo:** Google Gemini Pro  
            **Framework RAG:** LLaMaIndex  
            **Status:** ✅ Operacional
            """)
        
        with gr.Column():
            gr.Markdown("""
            #### 💡 Tips para Mejores Respuestas
            
            - ✏️ **Sé específico** - Pregunta sobre un tema concreto
            - 🎯 **Contexto** - Menciona el tema si es posible
            - 📚 **Segui-miento** - Puedes hacer preguntas relacionadas
            - 🔄 **Reformula** - Si no te gusta la respuesta, intenta de otro modo
            
            **Ejemplo de buena pregunta:**
            
            "¿Cuál es la fórmula para calcular el área de un triángulo y cómo se usa?"
            """)
    
    # Conectar eventos
    submit_btn.click(
        fn=responder,
        inputs=[pregunta_input, estudiante_input],
        outputs=respuesta_output
    ).then(
        lambda: logger.info("✅ Consulta completada"),
    )
    
    pregunta_input.submit(
        fn=responder,
        inputs=[pregunta_input, estudiante_input],
        outputs=respuesta_output
    )
    
    # Footer
    gr.Markdown("""
    ---
    **Laboratorio 8** - Universidad de Manizales | Ingeniería de Sistemas  
    Proyecto: Exploración de Repositorios y Plataformas de IA  
    Status: ✅ Producción | Versión: 2.0 | 2025
    """)


if __name__ == "__main__":
    logger.info("=" * 70)
    logger.info("🚀 Iniciando Interfaz Gradio")
    logger.info("=" * 70)
    logger.info("📍 URL: http://127.0.0.1:7860")
    logger.info("🔧 Para cerrar: Presiona Ctrl+C")
    logger.info("=" * 70)
    
    try:
        demo.launch(
            share=False,
            server_name="127.0.0.1",
            server_port=7860,
            show_error=True
        )
    except KeyboardInterrupt:
        logger.info("\n⚠️  Sistema detenido por el usuario")
    except Exception as e:
        logger.error(f"❌ Error fatal: {str(e)}", exc_info=True)
        sys.exit(1)