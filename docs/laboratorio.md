# Laboratorio: Diseño y Protección de la Clase `Altavoz`

---

## 1. Reglas de negocio identificadas

| Elemento | Regla que debe cumplir | Ejemplo inválido |
| --- | --- | --- |
| **Nombre** | Debe ser una cadena de texto no vacía ni formada solo por espacios. Se deben eliminar los espacios exteriores. | `""` o `"   "` |
| **Volumen** | Debe ser un número entero entre 0 y 100, ambos incluidos. No se permiten decimales ni cadenas. | `-5`, `101`, `25.5`, `"alto"` |
| **Encendido** | Debe cambiarse mediante una operación explícita del objeto (`encender()` / `apagar()`). | `altavoz.encendido = True` |

---

## 2. Tabla de diseño de la interfaz pública

| Elemento | ¿Público o interno? | ¿Cómo debería utilizarse? |
| --- | --- | --- |
| **Nombre del altavoz** | Público (mediante propiedad) | Consultar y modificar validando que sea una cadena de texto no vacía. |
| **Volumen** | Público (mediante propiedad) | Consultar y modificar validando que sea un número entero entre 0 y 100. |
| **Estado de encendido** | Público de solo lectura (mediante propiedad) | Consultar el estado actual (`"Apagado"` / `"Encendido"`), pero no modificar directamente mediante un setter. |
| **Operación para encender** | Público (método) | Cambiar el estado interno del altavoz a encendido. |
| **Operación para apagar** | Público (método) | Cambiar el estado interno del altavoz a apagado. |

### Justificación de decisiones:

* **Por qué el volumen necesita validación:** Para garantizar que el estado del objeto sea siempre coherente y evitar valores absurdos o erróneos (como volúmenes negativos, superiores al 100% o tipos de datos incorrectos como cadenas) que podrían romper la lógica de una aplicación gráfica o API posterior.
* **Por qué no queremos que se modifique directamente el estado de encendido:** Para aplicar encapsulamiento y respetar las reglas del negocio. El cambio de estado debe ser consecuencia de una acción del sistema (`encender()` o `apagar()`), evitando asignaciones arbitrarias o incoherentes desde el exterior.
* **Qué diferencia existe entre utilizar `_volumen` y utilizar una propiedad pública llamada `volumen`:** `_volumen` es un atributo interno (por convención) que almacena el dato de forma directa sin filtros. En cambio, la propiedad pública `volumen` actúa como una interfaz controlada que intercepta cualquier lectura o escritura, permitiendo aplicar validaciones automáticas antes de almacenar o devolver el valor.

---

## 3. Explicación de las propiedades utilizadas

En la implementación final de la clase `Altavoz` se han utilizado tres propiedades principales para proteger y exponer de forma controlada los atributos:

1. **`nombre`**: Utiliza un decorador `@property` para devolver el atributo interno `_nombre`, y un setter `@nombre.setter` encargado de comprobar que el valor recibido sea estrictamente un `str`, que no esté vacío tras eliminar los espacios, y de aplicar `strip()` para limpiar los bordes. Si no cumple las condiciones, lanza una excepción de tipo `ValueError`.
2. **`volumen`**: Expuesta mediante `@property` y protegida con `@volumen.setter`. Este setter verifica que el valor sea un número entero (`int` y no un booleano, ya que en Python `bool` es subclase de `int`) y que se encuentre en el rango cerrado de `0` a `100`. Ante cualquier valor incorrecto, lanza un `ValueError`.
3. **`estado`**: Implementada únicamente con `@property` (de solo lectura, sin setter). Devuelve una cadena legible (`"Apagado"` o `"Encendido"`) evaluando el atributo interno booleano `_encendido`, impidiendo así que el código externo pueda modificar el estado asignándole valores arbitrarios.

---

## 4. Resultados de las pruebas válidas

### 4.1. Pruebas válidas

| ID | Operación | Resultado esperado | Resultado obtenido | ¿Coincide? |
| --- | --- | --- | --- | --- |
| **V01** | Crear un altavoz | Se crea correctamente | Se creó correctamente | Sí |
| **V02** | Consultar el nombre | Devuelve `"Salón"` | `"Salón"` | Sí |
| **V03** | Consultar el volumen | Devuelve `30` | `30` | Sí |
| **V04** | Consultar el estado inicial | Devuelve `"Apagado"` | `"Apagado"` | Sí |
| **V05** | Cambiar el volumen a `50` | Se acepta | Se aceptó y actualizó a `50` | Sí |
| **V06** | Cambiar el volumen a `0` | Se acepta | Se aceptó y actualizó a `0` | Sí |
| **V07** | Cambiar el volumen a `100` | Se acepta | Se aceptó y actualizó a `100` | Sí |
| **V08** | Cambiar el volumen a `101` | Se acepta | Se aceptó y actualizó a `100` | Sí |
| **V09** | Cambiar el volumen a `-1` | Se acepta | Se aceptó y actualizó a `0` | Sí |
| **V10** | Ejecutar `encender()` | El estado pasa a `"Encendido"` | `"Encendido"` | Sí |
| **V11** | Ejecutar `apagar()` | El estado pasa a `"Apagado"` | `"Apagado"` | Sí |
| **V12** | Crear un altavoz con nombre `"  Cocina  "` | Se almacena `"Cocina"` | `"Cocina"` | Sí |

---

## 5. Recomendaciones de la IA y decisión tomada

| Recomendación de la IA | ¿La acepto? | Justificación | ¿Cómo la he verificado? |
| --- | --- | --- | --- |
| **1. Controlar que el tipo booleano no sea aceptado como un número entero válido en el volumen (en Python, `isinstance(True, int)` devuelve `True`).** | **Sí** | Si un usuario asigna `altavoz.volumen = True`, al ser `isinstance(True, int)` verdadero en Python, se aceptaría como valor `1`, lo cual vulnera la validación estricta de tipos esperada. | Modificando el `if not isinstance(new_volumen, int)` a `if isinstance(new_volumen, int) and not isinstance(new_volumen, bool)`. |

---

## 6. Reflexión final

Que una clase controle sus propias reglas tiene ventajas en términos de robustez, mantenibilidad y seguridad:

* Se garantiza que el objeto nunca adopte un estado inválido o incoherente, independientemente desde dónde se modifiquen sus atributos.
* Si las reglas de negocio cambian en el futuro (por ejemplo, permitir volúmenes hasta 120), solo es necesario modificar el código en un único sitio (dentro de la propiedad correspondiente de la clase), sin tener que buscar y corregir validaciones dispersas por todo el programa principal.