import sender_stand_request
import data


def get_new_user_token():
    """Genera un nuevo usuario y extrae su authToken."""
    # Usamos copy() para proteger el diccionario original
    current_user_body = data.user_body.copy()
    response = sender_stand_request.post_new_user(current_user_body)
    return response.json().get("authToken")


def get_kit_body(name):
    """Genera el cuerpo de la solicitud del kit con el nombre especificado."""
    current_kit_body = data.kit_body.copy()
    current_kit_body["name"] = name
    return current_kit_body


def positive_assert(kit_body):
    """Realiza las aserciones para pruebas positivas (Código 201)."""
    # 1. Obtener el token de un nuevo usuario
    auth_token = get_new_user_token()

    # 2. Enviar solicitud para crear el kit
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    # 3. Validar código de estado 201
    assert response.status_code == 201

    # 4. Validar que el campo 'name' en la respuesta coincida con el de la solicitud
    assert response.json()["name"] == kit_body["name"]


def negative_assert_code_400(kit_body):
    """Realiza las aserciones para pruebas negativas (Código 400)."""
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)
    assert response.status_code == 400


# ----------------- PRUEBAS -----------------

def test_create_kit_1_letter_in_name_get_success_response():
    """Prueba 1: El número permitido de caracteres (1). Resultado esperado: 201."""
    kit_body = get_kit_body("a")
    positive_assert(kit_body)


def test_create_kit_511_letters_in_name_get_success_response():
    """Prueba 2: El número permitido de caracteres (511). Resultado esperado: 201."""
    # Valor de prueba exacto de 511 caracteres
    kit_body = get_kit_body(
        "AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")

    # Reutilizamos la función de aserción positiva
    positive_assert(kit_body)


def test_create_kit_empty_name_get_error_response():
    """Prueba 3: El número de caracteres es menor que la cantidad permitida (0). Resultado esperado: 400."""
    # Valor de prueba: un string vacío
    kit_body = get_kit_body("")

    # Utilizamos la función de aserción negativa
    negative_assert_code_400(kit_body)


def test_create_kit_512_letters_in_name_get_error_response():
    """Prueba 4: El número de caracteres es mayor que la cantidad permitida (512). Resultado esperado: 400."""
    # Valor de prueba exacto de 512 caracteres
    kit_body = get_kit_body(
        "AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD")

    # Utilizamos la función de aserción negativa
    negative_assert_code_400(kit_body)


def test_create_kit_has_special_symbol_in_name_get_success_response():
    """Prueba 5: Se permiten caracteres especiales. Resultado esperado: 201."""
    # Usamos comillas simples para delimitar el string y evitar errores de sintaxis con las dobles
    kit_body = get_kit_body('"№%@\",')

    # Utilizamos la función de aserción positiva
    positive_assert(kit_body)


def test_create_kit_has_spaces_in_name_get_success_response():
    """Prueba 6: Se permiten espacios. Resultado esperado: 201."""
    kit_body = get_kit_body(" A Aaa ")

    # Reutilizamos la función de aserción positiva
    positive_assert(kit_body)


def test_create_kit_has_numbers_in_name_get_success_response():
    """Prueba 7: Se permiten números. Resultado esperado: 201."""
    kit_body = get_kit_body("123")

    # Reutilizamos la función de aserción positiva
    positive_assert(kit_body)


def test_create_kit_no_name_get_error_response():
    """Prueba 8: El parámetro no se pasa en la solicitud. Resultado esperado: 400."""
    # Cuerpo de la solicitud vacío, omitiendo el campo 'name'
    kit_body = {}

    # Utilizamos la función de aserción negativa
    negative_assert_code_400(kit_body)


def test_create_kit_number_in_name_get_error_response():
    """Prueba 9: Se ha pasado un tipo de parámetro diferente (número). Resultado esperado: 400."""
    kit_body = get_kit_body(123)

    # Utilizamos la función de aserción negativa
    negative_assert_code_400(kit_body)
