#!/usr/bin/env python3
"""
Verificación del Sistema RAG - Laboratorio 8
Ejecutar: python check_system.py
"""

import os
import sys
from pathlib import Path
import logging
from typing import Dict, List, Tuple

logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)


def verificar_python():
    """Verifica versión de Python."""
    version = sys.version_info
    logger.info(f"\n🐍 Python: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or version.minor < 8:
        logger.error("❌ Se requiere Python 3.8 o superior")
        return False
    
    logger.info("✅ Versión de Python compatible")
    return True


def verificar_estructura():
    """Verifica estructura de directorios."""
    logger.info("\n📁 Estructura de Directorios:")
    
    directorios_requeridos = {
        "docs": "Documentos de entrada",
        "src": "Código del sistema",
        "frontend": "Interfaz web",
    }
    
    faltantes = []
    
    for directorio, descripcion in directorios_requeridos.items():
        path = Path(directorio)
        if path.exists():
            logger.info(f"✅ {directorio}/ - {descripcion}")
        else:
            logger.error(f"❌ {directorio}/ - FALTANTE")
            faltantes.append(directorio)
    
    return len(faltantes) == 0


def verificar_dependencias():
    """Verifica dependencias instaladas."""
    logger.info("\n📦 Dependencias Requeridas:")
    
    dependencias = {
        "llama_index": "LlamaIndex",
        "google.generativeai": "Google Generative AI",
        "gradio": "Gradio",
        "dotenv": "Python Dotenv",
        "pandas": "Pandas",
        "matplotlib": "Matplotlib"
    }
    
    faltantes = []
    
    for modulo, nombre in dependencias.items():
        try:
            __import__(modulo)
            logger.info(f"✅ {nombre}")
        except ImportError:
            logger.error(f"❌ {nombre} - NO INSTALADA")
            faltantes.append(nombre)
    
    if faltantes:
        logger.warning(f"\n⚠️ Para instalar las dependencias faltantes:")
        logger.warning(f"   pip install -r requirements.txt")
    
    return len(faltantes) == 0


def verificar_configuracion():
    """Verifica configuración de ambiente."""
    logger.info("\n⚙️ Configuración:")
    
    # Verificar .env
    env_file = Path(".env")
    if env_file.exists():
        logger.info("✅ Archivo .env encontrado")
        
        # Verificar API Key
        if "GEMINI_API_KEY" in env_file.read_text():
            logger.info("✅ GEMINI_API_KEY configurada")
        else:
            logger.error("❌ GEMINI_API_KEY no encontrada en .env")
            return False
    else:
        logger.error("❌ Archivo .env no encontrado")
        logger.warning("   Ejecuta: python setup.py")
        return False
    
    return True


def verificar_documentos():
    """Verifica si hay documentos."""
    logger.info("\n📄 Documentos:")
    
    docs_path = Path("docs")
    if not docs_path.exists():
        logger.error("❌ Carpeta 'docs' no existe")
        return False
    
    archivos = list(docs_path.glob("*"))
    archivos = [f for f in archivos if f.is_file()]
    
    if not archivos:
        logger.warning("⚠️ No hay documentos en 'docs/'")
        logger.info("   Agrega archivos .pdf, .txt o .md a la carpeta 'docs/'")
        return False
    
    logger.info(f"✅ {len(archivos)} archivo(s) encontrado(s)")
    for archivo in archivos[:5]:
        logger.info(f"   - {archivo.name}")
    if len(archivos) > 5:
        logger.info(f"   ... y {len(archivos) - 5} más")
    
    return True


def verificar_indice():
    """Verifica si existe índice generado."""
    logger.info("\n🗂️ Índice Vectorial:")
    
    index_path = Path("index_data")
    if not index_path.exists():
        logger.warning("⚠️ Índice no generado")
        logger.info("   Ejecuta: python src/load_embeddings.py")
        return False
    
    archivos = list(index_path.rglob("*"))
    logger.info(f"✅ Índice existe ({len(archivos)} archivos)")
    
    return True


def mostrar_reporte(resultados):
    """Muestra reporte final."""
    logger.info("\n" + "="*60)
    logger.info("📊 REPORTE DE VERIFICACIÓN")
    logger.info("="*60)
    
    todos_ok = all(resultados.values())
    
    if todos_ok:
        logger.info("\n✨ SISTEMA LISTO - TODO ESTÁ BIEN ✨")
        logger.info("\n🚀 Próximos pasos:")
        logger.info("   1. python src/load_embeddings.py (si es primera vez)")
        logger.info("   2. python frontend/app.py (interfaz web)")
        logger.info("   3. O: python src/rag_pipeline.py (terminal)")
    else:
        logger.error("\n⚠️ PROBLEMAS DETECTADOS")
        logger.error("\nProblemas encontrados:")
        for item, ok in resultados.items():
            estado = "✅" if ok else "❌"
            logger.error(f"   {estado} {item}")
        
        logger.error("\n📖 Para solucionar:")
        logger.error("   1. Lee: README_MEJORADO.md")
        logger.error("   2. Ejecuta: python setup.py")
        logger.error("   3. Agrega documentos a 'docs/'")
    
    logger.info("\n" + "="*60 + "\n")
    
    return todos_ok


def main():
    """Ejecuta todas las verificaciones."""
    logger.info("\n" + "="*60)
    logger.info("🔍 VERIFICACIÓN DEL SISTEMA RAG")
    logger.info("="*60)
    
    resultados = {
        "Python": verificar_python(),
        "Estructura": verificar_estructura(),
        "Dependencias": verificar_dependencias(),
        "Configuración": verificar_configuracion(),
        "Documentos": verificar_documentos(),
        "Índice": verificar_indice(),
    }
    
    return mostrar_reporte(resultados)


if __name__ == "__main__":
    exito = main()
    sys.exit(0 if exito else 1)
