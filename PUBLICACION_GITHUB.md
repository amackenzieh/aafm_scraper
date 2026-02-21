# Guía de publicación en GitHub

## Pasos para publicar el proyecto

### 1. Preparar el repositorio local (si no lo has hecho)
```powershell
# Navega a la carpeta del proyecto
cd C:\Users\amcke\OneDrive\Documentos\GitHub\aafm_scraper

# Inicializa el repositorio git (si no existe)
git init

# Agrega todos los archivos
git add .

# Crea el primer commit
git commit -m "Inicial commit: AAFM Scraper v1.0.0"
```

### 2. Crear un repositorio en GitHub
1. Ve a https://github.com/new
2. Crea un repositorio con el nombre `aafm_scraper`
3. NO inicialices con README.md (ya tienes uno)
4. Copia la URL del repositorio (ej: https://github.com/tu-usuario/aafm_scraper.git)

### 3. Conectar tu repositorio local con GitHub
```powershell
# Agrega el remote (reemplaza con tu URL)
git remote add origin https://github.com/tu-usuario/aafm_scraper.git

# Verifica que se agregó correctamente
git remote -v

# Sube tu código a GitHub
git branch -M main
git push -u origin main
```

### 4. Verificar que todo subió correctamente
- Ve a https://github.com/tu-usuario/aafm_scraper
- Verifica que todos los archivos aparecen
- Confirma que el README.md se muestren en la página principal

## Estructura del proyecto creada

```
aafm_scraper/
├── aafm_scraper/
│   ├── __init__.py           # Hace que sea un paquete Python
│   └── aafm_scraper.py        # Código principal optimizado
├── examples.py                # Ejemplos de uso
├── requirements.txt           # Dependencias
├── setup.py                   # Configuración para instalación
├── README.md                  # Documentación principal
├── LICENSE                    # Licencia MIT
├── CONTRIBUTING.md           # Guía de contribución
└── .gitignore               # Archivos a ignorar
```

## Cambios realizados en el código

### Optimizaciones:
1. ✅ Removidas líneas de ejecución global (código de prueba)
2. ✅ Agregado main guard (`if __name__ == "__main__"`)
3. ✅ Corregida comparación booleana (`if notificar:` en lugar de `if notificar == True:`)
4. ✅ Creadas funciones helper para traducir parámetros (`_traducir_tipo_inversion`, `_traducir_apv`)
5. ✅ Removida duplicación de código
6. ✅ Agregada validación de parámetros con excepciones específicas
7. ✅ Mejorado manejo de errores (ahora captura `Exception as e`)
8. ✅ Agregadas funciones con caché (`get_administradoras`, `get_categorias`)
9. ✅ Corregido bug donde `representacion` estaba hard-coded a "decimal"

## Próximas mejoras recomendadas

1. **Agregar tests unitarios** (pytest)
   - Tests para cada función principal
   - Tests de validación de parámetros

2. **Agregar logging**
   - Reemplazar print statements con logging
   - Permitir niveles de verbosidad

3. **Agregar autenticación/caché avanzada**
   - Caché a disco para no recargar datos
   - Rate limiting para no sobrecargar el servidor

4. **Agregar más ejemplos**
   - Jupyter notebook con análisis
   - Script de análisis de datos

5. **CI/CD en GitHub**
   - GitHub Actions para tests automáticos
   - Publicación automática a PyPI

## Comandos útiles de Git

```powershell
# Ver estado
git status

# Ver cambios
git diff

# Crear una rama nueva
git checkout -b feature/nueva-feature

# Ver ramas
git branch -a

# Hacer commit
git commit -m "Descripción clara del cambio"

# Subir cambios
git push

# Actualizar desde remoto
git pull
```

## Publicar en PyPI (opcional, en el futuro)

Para hacer que tu paquete sea instalable con `pip install aafm-scraper`:

1. Crea una cuenta en https://pypi.org
2. Instala herramientas de construcción:
   ```powershell
   pip install build twine
   ```
3. Construye el paquete:
   ```powershell
   python -m build
   ```
4. Sube a PyPI:
   ```powershell
   twine upload dist/*
   ```

## Notas importantes

- Actualiza `https://github.com/tu-usuario` con tu nombre de usuario de GitHub
- Actualiza el campo `author_email` en `setup.py` con tu email real
- Completa el perfil de GitHub después de crear la cuenta
- Considera agregar un badge de licencia al README

## Soporte

Si encuentras problemas que, abre un issue en el repositorio o contacta al mantenedor.
