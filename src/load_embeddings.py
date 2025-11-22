# ============================================================
# /src/load_embeddings.py
# ============================================================


#!/usr/bin/env python3
"""
Generador de Índices Vectoriales - Laboratorio 8
Crea embeddings a partir de documentos educativos usando LLaMaIndex
"""

import os
import sys
import logging
from pathlib import Path
from typing import List, Dict
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext
from llama_index.core.node_parser import SimpleNodeParser
from llama_index.core.schema import Document

# Configurar logging profesional
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('load_embeddings.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def validar_entorno() -> bool:
    """
    Valida que el entorno esté configurado correctamente.
    
    Verifica:
    - Directorio docs/ existe
    - Directorio docs/ no está vacío
    
    Returns:
        True si es válido, False si no
    """
    docs_path = Path("docs")
    
    if not docs_path.exists():
        logger.error(f"❌ Carpeta 'docs' no encontrada")
        logger.info("📂 Creando carpeta 'docs'...")
        docs_path.mkdir(exist_ok=True)
        logger.warning("⚠️  Por favor, agrega archivos educativos a la carpeta 'docs'")
        logger.info("   • Formatos soportados: .pdf, .txt, .md, .docx")
        logger.info("   • Ejemplo: docs/matematica.pdf")
        return False
    
    # Listar archivos
    archivos = list(docs_path.glob("*"))
    archivos_validos = [f for f in archivos if f.is_file()]
    
    if not archivos_validos:
        logger.warning(f"⚠️  Carpeta 'docs' está vacía")
        logger.info("📂 Agrega archivos educativos a la carpeta 'docs'")
        return False
    
    logger.info(f"✅ Carpeta 'docs' encontrada con {len(archivos_validos)} archivo(s)")
    return True


def crear_indice(docs_path: str = "docs", index_path: str = "index_data") -> bool:
    """
    Crea y persiste el índice vectorial a partir de documentos.
    
    Pipeline:
    1. Carga documentos desde la carpeta
    2. Configura el parser de nodos (chunk_size, overlap)
    3. Crea índice vectorial con embeddings
    4. Persiste el índice en disk
    
    Args:
        docs_path: Ruta a la carpeta de documentos
        index_path: Ruta donde guardar el índice
    
    Returns:
        True si fue exitoso, False si falla
    """
    
    logger.info("=" * 75)
    logger.info("🚀 INICIANDO CREACIÓN DE ÍNDICES VECTORIALES")
    logger.info("=" * 75)
    
    docs_path = Path(docs_path)
    index_path = Path(index_path)
    
    try:
        # Paso 1: Validar entorno
        logger.info("\n📋 PASO 1: Validando entorno")
        logger.info("-" * 75)
        if not validar_entorno():
            logger.error("❌ Validación fallida")
            return False
        logger.info("✅ Entorno validado")
        
        # Paso 2: Cargar documentos
        logger.info("\n📂 PASO 2: Cargando documentos")
        logger.info("-" * 75)
        logger.info(f"   Leyendo desde: {docs_path.absolute()}")
        
        reader = SimpleDirectoryReader(str(docs_path))
        documents = reader.load_data()
        
        if not documents:
            logger.error("❌ No se encontraron documentos")
            return False
        
        logger.info(f"✅ {len(documents)} documento(s) cargado(s)")
        for i, doc in enumerate(documents, 1):
            logger.info(f"   {i}. {doc.metadata.get('file_name', 'Desconocido')}")
        
        # Paso 3: Configurar parser
        logger.info("\n⚙️  PASO 3: Configurando parser de nodos")
        logger.info("-" * 75)
        logger.info("   Chunk size: 512 caracteres")
        logger.info("   Overlap: 20 caracteres")
        
        node_parser = SimpleNodeParser.from_defaults(
            chunk_size=512,
            chunk_overlap=20
        )
        logger.info("✅ Parser configurado")
        
        # Paso 4: Crear índice
        logger.info("\n🔄 PASO 4: Creando índice vectorial")
        logger.info("-" * 75)
        logger.info("   Generando embeddings...")
        logger.info("   Construyendo estructura vectorial...")
        
        index = VectorStoreIndex.from_documents(
            documents,
            node_parser=node_parser,
            show_progress=True
        )
        
        logger.info("✅ Índice vectorial creado")
        
        # Paso 5: Persistir índice
        logger.info("\n💾 PASO 5: Persistiendo índice")
        logger.info("-" * 75)
        
        index_path.mkdir(parents=True, exist_ok=True)
        index.storage_context.persist(str(index_path))
        
        logger.info(f"✅ Índice guardado en: {index_path.absolute()}")
        
        # Resumen
        logger.info("\n" + "=" * 75)
        logger.info("✨ INDEXACIÓN COMPLETADA EXITOSAMENTE")
        logger.info("=" * 75)
        logger.info(f"📊 Estadísticas:")
        logger.info(f"   • Documentos procesados: {len(documents)}")
        logger.info(f"   • Ubicación del índice: {index_path.absolute()}")
        logger.info(f"   • Estado: ✅ Listo para consultas")
        logger.info("\n🎯 Próximos pasos:")
        logger.info("   1. python frontend/app.py → Interfaz web")
        logger.info("   2. python src/rag_pipeline.py → Terminal")
        logger.info("=" * 75)
        
        return True
        
    except Exception as e:
        logger.error(f"❌ Error durante la indexación: {str(e)}", exc_info=True)
        return False


if __name__ == "__main__":
    try:
        exito = crear_indice()
        
        if exito:
            logger.info("\n🎯 Sistema RAG listo para usar:")
            logger.info("   ├─ Interfaz Web: python frontend/app.py")
            logger.info("   ├─ Terminal: python src/rag_pipeline.py")
            logger.info("   └─ Menú: python run.py")
            sys.exit(0)
        else:
            logger.error("\n❌ No se pudo crear los índices")
            sys.exit(1)
            
    except KeyboardInterrupt:
        logger.warning("\n⚠️  Proceso interrumpido por el usuario")
        sys.exit(1)
    except Exception as e:
        logger.error(f"\n❌ Error fatal: {str(e)}", exc_info=True)
        sys.exit(1)

