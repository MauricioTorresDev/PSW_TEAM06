# Patrón AAA en Pruebas Unitarias

## ¿Qué es el patrón AAA?

Es una forma de organizar cada prueba unitaria en **3 secciones claras**:

### 1. Arrange (Preparar)
Se preparan todos los datos y condiciones necesarios antes de ejecutar la acción.

```python
base_datos = {"juan": {"password": "1234", "bloqueado": False}}
usuario = "juan"
password = "1234"
```

### 2. Act (Actuar)
Se ejecuta **una sola acción**, que es lo que queremos probar.

```python
resultado = login(usuario, password, base_datos)
```

### 3. Assert (Verificar)
Se valida que el resultado sea el esperado.

```python
assert resultado == "TOKEN_GENERADO"
```

## ¿Por qué usarlo?

- Hace las pruebas **fáciles de leer**.
- Cada prueba tiene **una sola responsabilidad**.
- Si falla, sabes **exactamente qué salió mal**.

## Cómo ejecutar las pruebas

Todas las pruebas:
```
python -m pytest test_login.py -v
```

Una prueba específica:
```
python -m pytest test_login.py::test_login_exitoso -v
```
