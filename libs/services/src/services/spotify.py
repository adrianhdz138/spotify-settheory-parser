import locale
import os

from dotenv import load_dotenv
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()


def obtener_accept_language():
    # Inicializa con la configuración regional del sistema operativo
    try:
        locale.setlocale(locale.LC_ALL, '')
    except locale.Error:
        pass
    
    # Obtiene el código de la configuración actual
    loc, _ = locale.getlocale()
    
    # Si no se detecta, busca en las variables de entorno o usa un valor por defecto
    if not loc:
        loc = os.getenv('LANG') or os.getenv('LC_ALL') or 'en_US'
        
    # Limpia la codificación (ej. 'es_MX.UTF-8' -> 'es_MX') y cambia '_' por '-'
    idioma_limpio = loc.split('.')[0]
    return idioma_limpio.replace('_', '-')


spotify = Spotify(
    auth_manager=SpotifyOAuth(
        scope = [
            'playlist-read-private',
            'playlist-modify-private',
        ],
    ),
    language=obtener_accept_language()
)


def authorize():
    """Punto de entrada para autenticar en entornos sin navegador (Docker/Termux)."""
    global spotify
    
    auth_manager = spotify.auth_manager
    auth_manager.open_browser = False  # Desactiva la apertura automática

    # Si ya existe un token válido en .cache, termina sin pedir URL
    token_info = auth_manager.validate_token(auth_manager.cache_handler.get_cached_token())
    if token_info:
        print("✅ Ya existe un token válido en .cache.")
        return

    auth_url = auth_manager.get_authorize_url()
    print(f"\n1. Abre esta URL en tu navegador:\n{auth_url}\n")
    
    response_url = input("2. Pega aquí la URL completa de callback a la que fuiste redirigido: ").strip()
    code = auth_manager.parse_response_code(response_url)
    
    # Obtiene el token y lo guarda automáticamente en .cache
    auth_manager.get_access_token(code, as_dict=False)
    print("✅ ¡Autorización exitosa! Token guardado en .cache.")
