# ============================================================
# /src/rag_pipeline.py
# ============================================================


#!/usr/bin/env python3
"""
Pipeline RAG Interactivo - Laboratorio 8
Implementa Retrieval Augmented Generation con LLaMaIndex y Google Gemini
"""

import os
import sys
import logging
import time
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from llama_index.core import StorageContext, load_index_from_storage
from typing import Tuple, Optional

# Configurar logging profesional
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('rag_pipeline.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def inicializar_sistema() -> Tuple[Optional[object], Optional[object]]:
    """
    Inicializa el sistema RAG completo.
    
    Valida:
    - Variables de entorno (GEMINI_API_KEY)
    - Índice LLaMaIndex (index_data/)
    - Conexión con APIs
    
    Returns:
        Tupla (query_engine, model) o (None, None) si falla
    """
    logger.info("=" * 70)
    logger.info("🚀 INICIALIZANDO SISTEMA RAG")
    logger.info("=" * 70)
    
    # Cargar variables de entorno
    load_dotenv()
    API_KEY = os.getenv("GEMINI_API_KEY")
    INDEX_PATH = os.getenv("INDEX_PATH", "index_data")
    
    # Validar API Key
    if not API_KEY:
        logger.error("❌ GEMINI_API_KEY no configurada en .env")
        logger.info("⚠️  Por favor, configura tu API Key en el archivo .env")
        return None, None
    
    logger.info("✅ GEMINI_API_KEY encontrada")
    
    # Configurar Gemini
    try:
        genai.configure(api_key=API_KEY)
        logger.info("✅ Conexión con Google Gemini establecida")
    except Exception as e:
        logger.error(f"❌ Error al configurar Google Gemini: {str(e)}")
        return None, None
    
    # Validar índice
    index_path = Path(INDEX_PATH)
    if not index_path.exists():
        logger.error(f"❌ Índice no encontrado en '{INDEX_PATH}'")
        logger.info("⚠️  Por favor, ejecuta: python src/load_embeddings.py")
        return None, None
    
    logger.info(f"✅ Directorio de índice encontrado: {INDEX_PATH}")
    
    # Cargar índice LLaMaIndex
    try:
        logger.info("📂 Cargando índice vectorial...")
        storage = StorageContext.from_defaults(persist_dir=INDEX_PATH)
        index = load_index_from_storage(storage)
        query_engine = index.as_query_engine(similarity_top_k=3)
        logger.info("✅ Índice LLaMaIndex cargado correctamente")
    except Exception as e:
        logger.error(f"❌ Error al cargar el índice: {str(e)}")
        return None, None
    
    # Inicializar modelo Gemini
    try:
        model = genai.GenerativeModel("gemini-pro")
        logger.info("✅ Modelo Gemini Pro inicializado")
    except Exception as e:
        logger.error(f"❌ Error al inicializar Gemini: {str(e)}")
        return None, None
    
    logger.info("=" * 70)
    logger.info("✨ SISTEMA RAG LISTO PARA CONSULTAS")
    logger.info("=" * 70)
    
    return query_engine, model


def procesar_pregunta(query_engine: object, model: object, pregunta: str) -> Tuple[str, float]:
    """
    Procesa una pregunta usando el pipeline RAG.
    
    Pipeline:
    1. LLaMaIndex recupera documentos similares
    2. Google Gemini genera respuesta contextualizada
    
    Args:
        query_engine: Motor de búsqueda LLaMaIndex
        model: Modelo Gemini Pro
        pregunta: Pregunta del usuario
    
    Returns:
        Tupla (respuesta, tiempo_procesamiento)
    
    Raises:
        ValueError: Si la pregunta está vacía
    """
    
    if not pregunta or not pregunta.strip():
        logger.warning("⚠️ Pregunta vacía recibida")
        return "⚠️ Por favor, escribe una pregunta válida", 0.0
    
    inicio = time.time()
    logger.info(f"📝 Procesando pregunta: {pregunta[:60]}...")
    
    try:
        # PASO 1: Recuperación (LLaMaIndex)
        logger.debug("🔍 [Paso 1] Recuperando documentos con LLaMaIndex...")
        retrieved_response = query_engine.query(pregunta)
        contexto = str(retrieved_response)
        
        logger.info(f"✅ [Paso 1] Documentos recuperados")
        logger.debug(f"Contexto: {contexto[:100]}...")
        
        # PASO 2: Generación (Google Gemini)
        logger.debug("🤖 [Paso 2] Generando respuesta con Gemini...")
        
        prompt = f"""Eres un asistente educativo profesional.
Tu objetivo es proporcionar respuestas claras, precisas y educativas.

CONTEXTO DE DOCUMENTOS:
{contexto}

PREGUNTA DEL ESTUDIANTE:
{pregunta}

INSTRUCCIONES:
1. Basa tu respuesta en el contexto proporcionado
2. Sé claro y evita jerga innecesaria  
3. Proporciona ejemplos o explicaciones cuando sea necesario
4. Si el contexto no contiene información suficiente, indícalo
5. Responde de forma educativa y constructiva

RESPUESTA:"""
        
        response = model.generate_content(prompt)
        tiempo = time.time() - inicio
        
        if response and response.text:
            logger.info(f"✅ [Paso 2] Respuesta generada en {tiempo:.2f}s")
            logger.info(f"✅ Consulta completada exitosamente")
            return response.text, tiempo
        else:
            logger.warning("⚠️ Gemini no generó contenido")
            return "⚠️ No se pudo generar una respuesta válida. Intenta reformular la pregunta.", tiempo
    
    except Exception as e:
        tiempo = time.time() - inicio
        logger.error(f"❌ Error procesando pregunta: {str(e)}", exc_info=True)
        return f"❌ Error del sistema: {str(e)}", tiempo


def mostrar_bienvenida():
    """Muestra interfaz de bienvenida"""
    print("\n" + "=" * 75)
    print("🤖 ASISTENTE EDUCATIVO INTELIGENTE - SISTEMA RAG")
    print("=" * 75)
    print("📚 Laboratorio 8: Exploración de Plataformas de IA")
    print("🏫 Universidad de Manizales")
    print("\n🔧 Pipeline RAG Interactivo:")
    print("   1. LLaMaIndex → Recupera documentos relevantes")
    print("   2. Google Gemini → Genera respuesta contextualizada")
    print("\n📋 COMANDOS:")
    print("   • Escribe tu pregunta normalmente")
    print("   • 'salir' o 'exit' - Terminar el programa")
    print("   • 'ayuda' - Ver comandos disponibles")
    print("   • 'stats' - Ver estadísticas de la sesión")
    print("=" * 75 + "\n")


def mostrar_ayuda():
    """Muestra menú de ayuda"""
    print("""
📖 AYUDA DEL SISTEMA
═══════════════════════════════════════════════════════════════════════════

🎯 COMANDOS DISPONIBLES:

  salir, exit, quit          Termina el programa
  ayuda, help, ?             Muestra este mensaje
  stats                      Estadísticas de la sesión
  clear, cls                 Limpia la pantalla

💡 CONSEJOS PARA MEJORES RESPUESTAS:

  1. Sé específico en tu pregunta
  2. Menciona el tema o contexto educativo
  3. Puedes hacer preguntas de seguimiento
  4. Si no te gusta la respuesta, reformula la pregunta

📝 EJEMPLOS DE PREGUNTAS VÁLIDAS:

  • "¿Qué es el área de un triángulo?"
  • "¿Cómo funcionan las derivadas en cálculo?"
  • "¿Cuáles son los conceptos básicos de IA?"
  • "¿Cómo se relacionan los transformers con los LLMs?"

═══════════════════════════════════════════════════════════════════════════
""")


def main():
    """
    Loop principal interactivo del asistente RAG.
    """
    
    mostrar_bienvenida()
    
    # Inicializar sistema
    query_engine, model = inicializar_sistema()
    if query_engine is None or model is None:
        logger.error("\n❌ No se pudo inicializar el sistema")
        sys.exit(1)
    
    # Estadísticas de sesión
    estadisticas = {
        "consultas": 0,
        "tiempo_total": 0.0,
        "tiempo_promedio": 0.0,
        "errores": 0
    }
    
    logger.info("✅ Sistema listo para responder preguntas\n")
    
    # Loop interactivo
    while True:
        try:
            pregunta = input("❓ Tu pregunta: ").strip()
            
            # Comandos especiales
            if pregunta.lower() in ["salir", "exit", "quit"]:
                logger.info("🚪 Cerrando sesión...")
                print("\n👋 ¡Hasta luego!")
                print(f"📊 Estadísticas de sesión:")
                print(f"   • Total consultas: {estadisticas['consultas']}")
                print(f"   • Tiempo total: {estadisticas['tiempo_total']:.2f}s")
                if estadisticas['consultas'] > 0:
                    print(f"   • Tiempo promedio: {estadisticas['tiempo_promedio']:.2f}s")
                print(f"   • Errores: {estadisticas['errores']}\n")
                break
            
            if pregunta.lower() in ["ayuda", "help", "?"]:
                mostrar_ayuda()
                continue
            
            if pregunta.lower() in ["stats", "estadisticas"]:
                if estadisticas['consultas'] > 0:
                    print(f"\n📊 ESTADÍSTICAS DE SESIÓN")
                    print(f"{'─' * 50}")
                    print(f"Consultas procesadas: {estadisticas['consultas']}")
                    print(f"Tiempo total: {estadisticas['tiempo_total']:.2f}s")
                    print(f"Tiempo promedio: {estadisticas['tiempo_promedio']:.2f}s")
                    print(f"Errores: {estadisticas['errores']}\n")
                else:
                    print("⚠️  No hay estadísticas aún\n")
                continue
            
            if pregunta.lower() in ["clear", "cls"]:
                os.system('cls' if os.name == 'nt' else 'clear')
                mostrar_bienvenida()
                continue
            
            if not pregunta:
                continue
            
            # Procesar pregunta
            respuesta, tiempo = procesar_pregunta(query_engine, model, pregunta)
            
            # Actualizar estadísticas
            estadisticas['consultas'] += 1
            estadisticas['tiempo_total'] += tiempo
            estadisticas['tiempo_promedio'] = estadisticas['tiempo_total'] / estadisticas['consultas']
            
            if "❌ Error" in respuesta:
                estadisticas['errores'] += 1
            
            # Mostrar respuesta
            print(f"\n💡 RESPUESTA:")
            print("─" * 75)
            print(f"{respuesta}")
            print("─" * 75)
            print(f"⏱️  Tiempo: {tiempo:.2f}s\n")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Programa interrumpido por el usuario")
            logger.info("Programa interrumpido con Ctrl+C")
            break
        
        except Exception as e:
            logger.error(f"Error en loop principal: {str(e)}", exc_info=True)
            estadisticas['errores'] += 1
            print(f"❌ Error inesperado: {str(e)}\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logger.error(f"Error fatal: {str(e)}", exc_info=True)
        sys.exit(1)

