def login(usuario, password, base_datos):
    if usuario not in base_datos:
        return "Usuario no existe"

    datos = base_datos[usuario]

    if datos["bloqueado"]:
        return "Usuario bloqueado"

    if datos["password"] == password:
        return "TOKEN_GENERADO"

    return "Password incorrecto"
