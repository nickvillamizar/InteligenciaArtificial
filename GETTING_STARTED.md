# GETTING STARTED

## 1. Instalar dependencias (1 min)
```bash
pip install -r requirements.txt
```

## 2. Configurar API Key (1 min)
```bash
# Copiar template
cp .env.example .env

# Editar .env y agregar tu API Key de Gemini
# https://aistudio.google.com
```

## 3. Generar índices (2-5 min)
```bash
python src/load_embeddings.py
```

## 4. Usar el sistema

**Opción A: Web (Recomendado)**
```bash
python frontend/app.py
# Abre: http://127.0.0.1:7860
```

**Opción B: Terminal**
```bash
python src/rag_pipeline.py
```

## Verificar configuración
```bash
python verify.py
```

## Documentación completa
Ver: `README.md`
