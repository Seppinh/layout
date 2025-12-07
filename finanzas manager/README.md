# Finanzas Manager

Aplicación web de gestión de finanzas personales construida con Flask.

## Desplegar en Vercel

### Importante: Limitación de SQLite en Vercel

⚠️ **NOTA CRÍTICA**: SQLite NO es persistente en Vercel. Los datos se perderán después de cada deployment o cuando la función serverless se reinicie.

Para una aplicación en producción, deberías migrar a una base de datos en la nube como:
- **PostgreSQL** (Supabase, Neon, Railway)
- **MongoDB** (MongoDB Atlas)
- **MySQL** (PlanetScale)

### Pasos para desplegar:

1. **Instala Vercel CLI** (opcional):
   ```bash
   npm i -g vercel
   ```

2. **Desde la interfaz web de Vercel**:
   - Ve a [vercel.com](https://vercel.com)
   - Haz clic en "Add New Project"
   - Importa tu repositorio de GitHub (primero sube tu código a GitHub)
   - Vercel detectará automáticamente la configuración

3. **Desde la terminal**:
   ```bash
   vercel
   ```

### Archivos de configuración incluidos:

- `vercel.json`: Configuración de Vercel
- `requirements.txt`: Dependencias de Python
- `.vercelignore`: Archivos a ignorar

### Para desarrollo local:

```bash
python app.py
```

La aplicación estará disponible en `http://localhost:5000`
