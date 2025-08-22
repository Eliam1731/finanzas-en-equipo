import os

# Definimos las carpetas y archivos
structure = {
    "app": {
        "__init__.py": "",
        "main.py": """from fastapi import FastAPI
from app.core.config import settings
from app.api.routers import health as health_router

app = FastAPI(title=settings.app_name)

app.include_router(health_router.router, prefix="/api")

@app.get("/")
def root():
    return {"app": settings.app_name, "env": settings.app_env}
""",
        "api": {
            "__init__.py": "",
            "deps.py": "# Dependencias comunes (DB, auth, etc.)\n",
            "routers": {
                "__init__.py": "",
                "health.py": """from fastapi import APIRouter

router = APIRouter()

@router.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
"""
            }
        },
        "core": {
            "__init__.py": "",
            "config.py": """from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    app_env: str = os.getenv("APP_ENV", "dev")
    app_name: str = os.getenv("APP_NAME", "finanzas-en-equipo")

settings = Settings()
"""
        },
        "domain": {
            "__init__.py": "",
            "models.py": "# Modelos de SQLAlchemy (Día 2)\n",
            "schemas.py": "# Esquemas de Pydantic (Día 2)\n",
            "calc.py": "# Lógica de cálculo de cuotas (Día 3)\n",
            "payments.py": "# Manejo de pagos (Día 7)\n",
            "telegram_bot.py": "# Funciones del bot de Telegram (Día 5)\n"
        }
    }
}

def create_structure(base_path, struct):
    for name, content in struct.items():
        path = os.path.join(base_path, name)
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

if __name__ == "__main__":
    create_structure(".", structure)
    print("✅ Estructura creada con éxito")
