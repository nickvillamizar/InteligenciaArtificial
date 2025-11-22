#!/usr/bin/env python3
"""
Script de inicio simplificado para el sistema RAG.
Ejecutar: python run.py
"""

import subprocess
import sys
import os
from pathlib import Path


def mostrar_menu():
    """Muestra el menú de inicio."""
    print("\n" + "="*60)
    print("🤖 SISTEMA RAG - LABORATORIO 8")
    print("="*60)
    print("""
1️⃣  Verificar Sistema
2️⃣  Configurar Proyecto
3️⃣  Generar Índices
4️⃣  Interfaz Web (Gradio)
5️⃣  Asistente en Terminal
6️⃣  Salir
    """)
    print("="*60)


def verificar_sistema():
    """Ejecuta verificación del sistema."""
    print("\n🔍 Verificando sistema...\n")
    subprocess.run([sys.executable, "check_system.py"])


def configurar_proyecto():
    """Ejecuta script de configuración."""
    print("\n⚙️ Configurando proyecto...\n")
    subprocess.run([sys.executable, "setup.py"])


def generar_indices():
    """Genera los índices."""
    print("\n📚 Generando índices...\n")
    subprocess.run([sys.executable, "src/load_embeddings.py"])


def interfaz_web():
    """Inicia la interfaz web."""
    print("\n🎨 Iniciando interfaz web...\n")
    print("Abre tu navegador en: http://127.0.0.1:7860\n")
    subprocess.run([sys.executable, "frontend/app.py"])


def asistente_terminal():
    """Inicia el asistente en terminal."""
    print("\n💬 Iniciando asistente en terminal...\n")
    subprocess.run([sys.executable, "src/rag_pipeline.py"])


def main():
    """Menú principal."""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-6): ").strip()
        
        if opcion == "1":
            verificar_sistema()
        elif opcion == "2":
            configurar_proyecto()
        elif opcion == "3":
            generar_indices()
        elif opcion == "4":
            interfaz_web()
        elif opcion == "5":
            asistente_terminal()
        elif opcion == "6":
            print("\n👋 ¡Hasta luego!\n")
            break
        else:
            print("\n❌ Opción inválida. Intenta de nuevo.\n")
        
        input("\nPresiona ENTER para continuar...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrumpido.\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        sys.exit(1)
