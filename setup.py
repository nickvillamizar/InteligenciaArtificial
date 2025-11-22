#!/usr/bin/env python3
"""
Script de configuración inicial del proyecto RAG.
Ejecutar: python setup.py
"""

import os
import sys
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)


def crear_estructura_directorios():
    """Crea la estructura de directorios necesaria."""
    directorios = [
        "docs",
        "index_data",
        "logs"
    ]
    
    for directorio in directorios:
        path = Path(directorio)
        if not path.exists():
            path.mkdir(exist_ok=True)
            logger.info(f"✅ Directorio creado: {directorio}/")
        else:
            logger.info(f"ℹ️ Directorio ya existe: {directorio}/")


def crear_env_si_no_existe():
    """Crea archivo .env si no existe."""
    env_file = Path(".env")
    example_file = Path(".env.example")
    
    if env_file.exists():
        logger.info("ℹ️ Archivo .env ya existe")
        return
    
    if example_file.exists():
        content = example_file.read_text()
        env_file.write_text(content)
        logger.info("✅ Archivo .env creado desde .env.example")
        logger.warning("⚠️ IMPORTANTE: Edita .env y agrega tu GEMINI_API_KEY")
    else:
        # Crear .env desde cero
        env_content = """# Configuración del Sistema RAG - Laboratorio 8

# API Key de Google Generative AI (obtén tu key en: https://aistudio.google.com)
GEMINI_API_KEY=tu_api_key_aqui

# Configuración opcional del logging
LOG_LEVEL=INFO

# Configuración de índices
INDEX_PATH=index_data
DOCS_PATH=docs

# Configuración de Gradio
GRADIO_SHARE=False
GRADIO_SERVER_NAME=127.0.0.1
GRADIO_SERVER_PORT=7860
"""
        env_file.write_text(env_content)
        logger.info("✅ Archivo .env creado")
        logger.warning("⚠️ IMPORTANTE: Edita .env y agrega tu GEMINI_API_KEY")


def mostrar_instrucciones():
    """Muestra instrucciones de uso."""
    print("\n" + "="*70)
    print("🎉 CONFIGURACIÓN COMPLETADA - SISTEMA RAG LISTO")
    print("="*70)
    print("""
📚 PRÓXIMOS PASOS:

1. 🔑 Configurar API Key
   - Abre: https://aistudio.google.com
   - Crea una API Key gratuita
   - Edita .env y añade: GEMINI_API_KEY=tu_clave
   
2. 📄 Agregar Documentos
   - Coloca tus archivos PDF, TXT o MD en la carpeta 'docs/'
   - Ejemplos: tema_1.pdf, apuntes.txt, etc.
   
3. 🔍 Generar Índices
   python src/load_embeddings.py
   
4. 🚀 Ejecutar el Asistente
   
   Opción A (Recomendado - Interfaz Web):
   python frontend/app.py
   Luego abre: http://127.0.0.1:7860
   
   Opción B (Terminal):
   python src/rag_pipeline.py

⚙️ COMANDOS ÚTILES:

- Ver estado: python src/utils.py
- Limpiar índices: Elimina la carpeta 'index_data/'
- Reinstalar dependencias: pip install -r requirements.txt --upgrade

📖 DOCUMENTACIÓN:
- Lee: README_MEJORADO.md para guía completa
- Lee: docs/README.md para información de documentos

❓ ¿PROBLEMAS?
- Verifica que tu API Key sea correcta
- Asegúrate que hay documentos en 'docs/'
- Revisa los logs para errores detallados

""" + "="*70 + "\n")


def main():
    """Ejecuta el setup completo."""
    print("\n" + "="*70)
    print("🚀 INICIALIZANDO SISTEMA RAG - LABORATORIO 8")
    print("="*70 + "\n")
    
    # Crear estructura
    logger.info("📁 Creando estructura de directorios...")
    crear_estructura_directorios()
    
    # Crear .env
    logger.info("\n⚙️ Configurando variables de entorno...")
    crear_env_si_no_existe()
    
    # Mostrar instrucciones finales
    mostrar_instrucciones()


if __name__ == "__main__":
    main()
