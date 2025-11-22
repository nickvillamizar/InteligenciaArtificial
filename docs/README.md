# Documentos para el Sistema RAG

Esta carpeta contiene los documentos que se procesarán y indexarán para el sistema RAG.

## Formatos Soportados
- `.pdf` - Documentos PDF
- `.txt` - Archivos de texto plano
- `.md` - Archivos Markdown
- `.docx` - Documentos Word

## Instrucciones

1. **Coloca tus documentos aquí** - Agrega los archivos que deseas que el asistente utilice como base de conocimiento

2. **Genera los índices** - Ejecuta:
   ```bash
   python src/load_embeddings.py
   ```

3. **Usa el asistente** - Ahora puedes hacer preguntas sobre el contenido de tus documentos

## Notas Importantes
- Los documentos se procesarán automáticamente
- El sistema creará un índice vectorial en `index_data/`
- Se recomienda que los documentos tengan al menos 500 caracteres
- Para mejor rendimiento, usa documentos con contenido estructurado y claro

## Ejemplo de Estructura
```
docs/
├── tema_1.pdf
├── tema_2.txt
├── apuntes.md
└── referencias.docx
```
