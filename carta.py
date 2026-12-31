"""Ejecuta este archivo y la animación se abre en tu navegador."""
import webbrowser
from pathlib import Path

pagina = Path(__file__).resolve().parent / "index.html"
webbrowser.open(pagina.as_uri())
