"""
Utilidades y funciones auxiliares para el sistema RAG.
"""

import os
from pathlib import Path
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


def obtener_archivos_docs(extension: Optional[str] = None) -> List[str]:
    """
    Obtiene lista de archivos en la carpeta docs.
    
    Args:
        extension: Extensión a filtrar (.pdf, .txt, etc.)
    
    Returns:
        Lista de rutas de archivos
    """
    docs_path = Path("docs")
    if not docs_path.exists():
        return []
    
    archivos = []
    
    if extension:
        archivos = list(docs_path.glob(f"*{extension}"))
    else:
        archivos = list(docs_path.glob("*"))
    
    return [str(f) for f in archivos if f.is_file()]


def limpiar_cache():
    """
    Limpia el índice cacheado. Útil para regenerar embeddings.
    """
    index_path = Path("index_data")
    
    if not index_path.exists():
        logger.warning("No hay índice para limpiar")
        return False
    
    try:
        import shutil
        shutil.rmtree(index_path)
        logger.info(f"✅ Índice eliminado: {index_path}")
        return True
    except Exception as e:
        logger.error(f"❌ Error al limpiar cache: {e}")
        return False


def validar_configuracion() -> bool:
    """
    Valida que el entorno esté correctamente configurado.
    
    Returns:
        True si todo está bien, False si hay errores
    """
    from dotenv import load_dotenv
    
    load_dotenv()
    
    errores = []
    
    # Validar API Key
    if not os.getenv("GEMINI_API_KEY"):
        errores.append("❌ GEMINI_API_KEY no configurada en .env")
    
    # Validar carpeta docs
    if not Path("docs").exists():
        errores.append("❌ Carpeta 'docs' no existe")
    
    # Verificar documentos
    docs = obtener_archivos_docs()
    if not docs:
        errores.append("❌ No hay documentos en 'docs/'")
    
    if errores:
        for error in errores:
            logger.error(error)
        return False
    
    logger.info("✅ Configuración validada correctamente")
    return True


def obtener_estadisticas_indice() -> dict:
    """
    Obtiene estadísticas del índice.
    
    Returns:
        Diccionario con estadísticas
    """
    index_path = Path("index_data")
    
    if not index_path.exists():
        return {"estado": "no_existe"}
    
    try:
        # Contar archivos de índice
        archivos = list(index_path.rglob("*"))
        
        return {
            "estado": "existe",
            "ubicacion": str(index_path.absolute()),
            "archivos": len(archivos),
            "tamaño_mb": sum(f.stat().st_size for f in index_path.rglob("*")) / (1024 * 1024)
        }
    except Exception as e:
        logger.error(f"Error al obtener estadísticas: {e}")
        return {"estado": "error", "mensaje": str(e)}


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    print("📊 Estadísticas del Sistema RAG")
    print("=" * 50)
    
    # Validar configuración
    if validar_configuracion():
        print("\n✅ Sistema configurado correctamente\n")
    
    # Mostrar estadísticas
    stats = obtener_estadisticas_indice()
    print(f"Estado del índice: {stats.get('estado')}")
    if stats.get('estado') == 'existe':
        print(f"  Ubicación: {stats.get('ubicacion')}")
        print(f"  Archivos: {stats.get('archivos')}")
        print(f"  Tamaño: {stats.get('tamaño_mb'):.2f} MB")
    
    # Archivos en docs
    docs = obtener_archivos_docs()
    print(f"\nDocumentos en 'docs/': {len(docs)}")
    for doc in docs[:5]:
        print(f"  - {Path(doc).name}")
    if len(docs) > 5:
        print(f"  ... y {len(docs) - 5} más")
