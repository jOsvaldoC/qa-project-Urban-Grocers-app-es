import requests
import configuration
import data


def post_new_user(body):
    """Crea un nuevo usuario y devuelve la respuesta de la API."""
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body,
                         headers=data.headers)


def post_new_client_kit(kit_body, auth_token):
    """Crea un nuevo kit para el usuario utilizando su token de autorización."""
    # Copiamos los headers para no mutar el diccionario original
    current_headers = data.headers.copy()

    # Agregamos el header Authorization basado en la referencia de "agregar_kit.png"
    current_headers["Authorization"] = f"Bearer {auth_token}"

    return requests.post(configuration.URL_SERVICE + configuration.KITS_PATH,
                         json=kit_body,
                         headers=current_headers)
