from login import login


# Caso 1: Usuario no existe
def test_usuario_no_existe():

    # ===================================
    # ARRANGE → Preparar escenario
    # ===================================
    base_datos = {
        "juan": {"password": "1234", "bloqueado": False}
    }
    usuario = "pedro"
    password = "1234"

    # ===================================
    # ACT → Ejecutar UNA acción
    # ===================================
    resultado = login(usuario, password, base_datos)

    # ===================================
    # ASSERT → Validar UN resultado
    # ===================================
    assert resultado == "Usuario no existe"


# Caso 2: Usuario bloqueado
def test_usuario_bloqueado():

    # ===== ARRANGE =====
    base_datos = {
        "juan": {"password": "1234", "bloqueado": True}
    }
    usuario = "juan"
    password = "1234"

    # ===== ACT =====
    resultado = login(usuario, password, base_datos)

    # ===== ASSERT =====
    assert resultado == "Usuario bloqueado"


# Caso 3: Login exitoso
def test_login_exitoso():

    # ===== ARRANGE =====
    base_datos = {
        "juan": {"password": "1234", "bloqueado": False}
    }
    usuario = "juan"
    password = "1234"

    # ===== ACT =====
    resultado = login(usuario, password, base_datos)

    # ===== ASSERT =====
    assert resultado == "TOKEN_GENERADO"
