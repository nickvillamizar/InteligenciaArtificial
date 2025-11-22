#!/usr/bin/env python3
"""
Verificador de Instalación - Laboratorio 8
Verifica que todos los componentes estén configurados correctamente
"""

import os
import sys
from pathlib import Path

def check_all():
    """Verifica componentes críticos"""
    
    print("\n" + "=" * 70)
    print("✅ VERIFICACIÓN DEL SISTEMA RAG")
    print("=" * 70)
    
    checks = []
    
    # 1. Python version
    print(f"\n🐍 Python: {sys.version.split()[0]}", end="")
    if sys.version_info >= (3, 8):
        print(" ✅")
        checks.append(True)
    else:
        print(" ❌ (Se requiere 3.8+)")
        checks.append(False)
    
    # 2. Directorios
    dirs = {"docs": "Documentos", "src": "Código", "frontend": "Frontend"}
    print(f"\n📁 Directorios:")
    for dir_name, desc in dirs.items():
        exists = Path(dir_name).exists()
        status = "✅" if exists else "❌"
        print(f"   {status} {dir_name}/ - {desc}")
        checks.append(exists)
    
    # 3. Archivos críticos
    print(f"\n📄 Archivos críticos:")
    files = {
        ".env": "Configuración",
        "requirements.txt": "Dependencias",
        "frontend/app.py": "Interfaz web",
        "src/rag_pipeline.py": "Pipeline RAG",
        "src/load_embeddings.py": "Generador índices"
    }
    for file_name, desc in files.items():
        exists = Path(file_name).exists()
        status = "✅" if exists else "❌"
        print(f"   {status} {file_name} - {desc}")
        checks.append(exists)
    
    # 4. .env config
    print(f"\n🔑 Configuración (.env):")
    if Path(".env").exists():
        with open(".env", "r") as f:
            content = f.read()
            has_key = "GEMINI_API_KEY" in content
            if has_key and len(content.split("=")[1]) > 10:
                print("   ✅ GEMINI_API_KEY configurada")
                checks.append(True)
            else:
                print("   ❌ GEMINI_API_KEY no válida")
                checks.append(False)
    else:
        print("   ⚠️  .env no encontrado (ejecuta: cp .env.example .env)")
        checks.append(False)
    
    # 5. Índices
    print(f"\n📦 Índices:")
    index_exists = Path("index_data").exists()
    status = "✅" if index_exists else "⏳ No generados aún"
    print(f"   {status} index_data/")
    if not index_exists:
        print("      Ejecuta: python src/load_embeddings.py")
    
    # Resumen
    print("\n" + "=" * 70)
    if all(checks):
        print("✅ TODOS LOS COMPONENTES LISTOS")
        print("\nPróximos pasos:")
        if not index_exists:
            print("1. python src/load_embeddings.py  (generar índices)")
            print("2. python frontend/app.py         (abrir interfaz web)")
        else:
            print("1. python frontend/app.py         (interfaz web)")
            print("2. python src/rag_pipeline.py     (terminal)")
    else:
        print("⚠️  ALGUNOS COMPONENTES FALTA N CONFIGURAR")
        print("Verifica los errores arriba y resuelve")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    check_all()
