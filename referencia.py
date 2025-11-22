#!/usr/bin/env python3
"""
Archivo de referencia rápida del proyecto.
Ejecutar: python referencia.py
"""

def mostrar_referencia_rapida():
    """Muestra referencia rápida del sistema."""
    
    contenido = """
╔════════════════════════════════════════════════════════════════════════════╗
║           🤖 SISTEMA RAG - REFERENCIA RÁPIDA                              ║
║           Laboratorio 8 - Profundización en Inteligencia Artificial      ║
╚════════════════════════════════════════════════════════════════════════════╝

┌─ 📋 ARCHIVOS PRINCIPALES ─────────────────────────────────────────────────┐
│                                                                            │
│  frontend/app.py              → Interfaz Gradio (web)                    │
│  src/load_embeddings.py       → Genera índices vectoriales              │
│  src/rag_pipeline.py          → Asistente en terminal                   │
│  src/adaptive_query.py        → Adaptación por nivel                    │
│  src/utils.py                 → Utilidades del sistema                  │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ 🚀 COMANDOS RÁPIDOS ─────────────────────────────────────────────────────┐
│                                                                            │
│  python setup.py                    → Configuración inicial               │
│  python check_system.py             → Verificar sistema                   │
│  python run.py                      → Menú interactivo                    │
│  python src/load_embeddings.py      → Generar índices                     │
│  python src/rag_pipeline.py         → Asistente en terminal              │
│  python frontend/app.py             → Interfaz web (localhost:7860)       │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ ⚙️  CONFIGURACIÓN RÁPIDA ──────────────────────────────────────────────┐
│                                                                            │
│  1. pip install -r requirements.txt                                       │
│  2. python setup.py                                                       │
│  3. Edita .env con tu GEMINI_API_KEY                                      │
│  4. Coloca documentos en docs/                                            │
│  5. python src/load_embeddings.py                                         │
│  6. python frontend/app.py                                                │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ 📚 DOCUMENTACIÓN ────────────────────────────────────────────────────────┐
│                                                                            │
│  INICIO_RAPIDO.md          → Pasos iniciales (5 minutos)                 │
│  README.md                 → Descripción general                         │
│  README_MEJORADO.md        → Guía completa y detallada                   │
│  CONFIGURACION.md          → Personalización del sistema                 │
│  TROUBLESHOOTING.md        → Solución de problemas                       │
│  MEJORAS_REALIZADAS.md     → Resumen de cambios                          │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ 📁 ESTRUCTURA DEL PROYECTO ──────────────────────────────────────────────┐
│                                                                            │
│  LABIAREPO/                                                               │
│  ├── frontend/            → Interfaz web                                  │
│  ├── src/                 → Código principal                              │
│  ├── docs/                → Tus documentos (agrégalos aquí)              │
│  ├── index_data/          → Índices (se crea automáticamente)            │
│  ├── *.md                 → Documentación                                 │
│  ├── requirements.txt     → Dependencias                                  │
│  ├── .env                 → Configuración (crear desde .env.example)     │
│  └── *.py                 → Scripts de utilidad                          │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ 🔧 VARIABLES DE ENTORNO ──────────────────────────────────────────────────┐
│                                                                            │
│  GEMINI_API_KEY        → Tu clave de API (requerida)                     │
│  INDEX_PATH            → Ruta del índice (default: index_data)           │
│  DOCS_PATH             → Ruta de documentos (default: docs)              │
│  LOG_LEVEL             → Nivel de logging (default: INFO)                │
│                                                                            │
│  Obtén tu clave en: https://aistudio.google.com                          │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ 🎯 CARACTERÍSTICAS CLAVE ────────────────────────────────────────────────┐
│                                                                            │
│  ✅ RAG (Retrieval Augmented Generation)                                 │
│  ✅ Búsqueda vectorial con LlamaIndex                                    │
│  ✅ Generación de texto con Google Gemini                                │
│  ✅ Interfaz web moderna con Gradio                                      │
│  ✅ Interfaz en terminal interactiva                                     │
│  ✅ Adaptación de respuestas por nivel                                   │
│  ✅ Manejo completo de errores                                           │
│  ✅ Logging profesional                                                  │
│  ✅ Soporta múltiples formatos de documento                              │
│  ✅ Índices persistentes                                                 │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ ❓ PROBLEMAS COMUNES ──────────────────────────────────────────────────┐
│                                                                            │
│  Problema                  │ Solución                                    │
│  ─────────────────────────┼────────────────────────────────────────     │
│  Módulo no encontrado      │ pip install -r requirements.txt             │
│  API Key no configurada    │ Edita .env con tu clave                     │
│  Índice no encontrado      │ python src/load_embeddings.py               │
│  Puerto 7860 ocupado       │ Edita frontend/app.py línea final          │
│  Respuestas lentas         │ Reduce documentos o top_k                   │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

┌─ 📞 INFORMACIÓN DEL PROYECTO ─────────────────────────────────────────────┐
│                                                                            │
│  Autor:        Nicolas Ramirez Villamizar                                │
│  Institución:  Universidad de Manizales                                  │
│  Programa:     Ingeniería de Sistemas y Telecomunicaciones              │
│  Versión:      2.0 (Mejorada)                                            │
│  Estado:       ✅ Funcional y Productivo                                 │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘

╔════════════════════════════════════════════════════════════════════════════╗
║  🎓 Para más información, lee:                                            ║
║  - INICIO_RAPIDO.md (5 minutos)                                           ║
║  - README_MEJORADO.md (completo)                                          ║
║  - TROUBLESHOOTING.md (problemas)                                         ║
╚════════════════════════════════════════════════════════════════════════════╝

    """
    
    print(contenido)


def mostrar_cheat_sheet():
    """Muestra un cheat sheet de comandos."""
    
    cheat = """
╔════════════════════════════════════════════════════════════════════════════╗
║                          ⌨️  CHEAT SHEET                                   ║
╚════════════════════════════════════════════════════════════════════════════╝

INSTALACIÓN
───────────
  pip install -r requirements.txt     # Instalar dependencias
  python setup.py                     # Configuración inicial
  
CONFIGURACIÓN
─────────────
  cp .env.example .env                # Crear archivo .env
  # Edita .env y agrega tu GEMINI_API_KEY
  
PREPARACIÓN
───────────
  mkdir docs                           # Crear carpeta si no existe
  # Coloca tus documentos en docs/
  python src/load_embeddings.py       # Generar índices
  
EJECUCIÓN
─────────
  python frontend/app.py              # Interfaz web
  python src/rag_pipeline.py          # Terminal
  python run.py                       # Menú interactivo
  
VERIFICACIÓN
────────────
  python check_system.py              # Verificar configuración
  python src/utils.py                 # Ver estadísticas
  
LIMPIAR
───────
  rmdir index_data /s /q              # Limpiar índices (Windows)
  rm -rf index_data                   # Limpiar índices (Mac/Linux)

    """
    
    print(cheat)


def main():
    """Menú principal."""
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "cheat":
        mostrar_cheat_sheet()
    else:
        mostrar_referencia_rapida()


if __name__ == "__main__":
    main()
