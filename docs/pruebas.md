# Documentación de pruebas automatizadas — `Altavoz` (`pytest`)

## 1. Relación de requisitos comprobados

A partir de las reglas del laboratorio y del conjunto de pruebas planteado, se observa la siguiente cobertura:

* **Creación y datos iniciales:** se comprueba la asignación de un nombre válido (incluido el recorte de espacios exteriores en un caso), la existencia de un volumen inicial dentro de un rango y el estado inicial apagado.
* **Modificación de volumen en límites y valores intermedios:** se plantean comprobaciones para valores de volumen `0`, `50` y `100`, así como pruebas para valores fuera del rango (`-1` y `101`).
* **Cambio de estado (`encender` y `apagar`):** existen pruebas orientadas a comprobar el paso a estado encendido y el apagado posterior.
* **Validación de errores (`pytest.raises`):** se incluye una prueba para cadena vacía en el nombre esperando `ValueError`.

---

## 2. Descripción de los principales casos de prueba

### Comportamientos no comprobados actualmente

* **Validación estricta de `ValueError` en datos inválidos:** según las reglas de la clase, los datos no válidos deben provocar `ValueError`, pero en las pruebas actuales solo se verifica con `pytest.raises(ValueError)` el caso de nombre vacío `""`, sin comprobar el resto de entradas inválidas (como nombres no cadena, espacios en blanco, volumen no entero, booleanos, cadenas o flotantes).
* **Restricción de escritura directa en la propiedad de estado:** no se comprueba si intentar asignar directamente a la propiedad pública de estado está bloqueado o genera error.
* **Transiciones repetidas o inválidas de estado:** no se evalúa qué ocurre al encender un altavoz ya encendido o apagar uno ya apagado, ni su interacción con el volumen.
* **Volumen inicial explícito:** no hay una comprobación directa de que el volumen inicial asignado al construir el objeto coincida exactamente con el argumento pasado (por ejemplo, `30`).

### Nuevos casos de prueba propuestos y su utilidad

#### Casos positivos

1. **Volumen inicial exacto al construir:** verificar que al instanciar con volumen inicial `30`, la propiedad de volumen devuelve exactamente `30`.
* *Utilidad:* asegura que el constructor inicializa el volumen sin alteraciones ni valores por defecto inesperados.


2. **Recorte de espacios al modificar el nombre mediante propiedad:** asignar un nombre con espacios al inicio y al final tras crear el objeto y verificar que se almacena sin espacios exteriores.
* *Utilidad:* comprueba que la regla de limpieza de espacios funciona tanto en la creación como en la reasignación.


3. **Encendido y apagado secuencial:** encender el altavoz, comprobar el estado encendido, apagarlo y comprobar el estado apagado.
* *Utilidad:* valida el ciclo completo de uso habitual del dispositivo.



#### Casos negativos

1. **Nombre formado solo por espacios en blanco:** evaluar qué ocurre al pasar `"   "` como nombre.
* *Utilidad:* evita que una cadena con espacios pase como nombre válido si la regla exige texto no vacío tras recortar espacios.


2. **Nombre de tipo no textual:** probar con valores no cadena (por ejemplo, un número o `None`) para verificar el rechazo mediante `ValueError`.
* *Utilidad:* garantiza que se cumple la regla de exigir `ValueError` ante tipos inválidos.


3. **Volumen fuera de rango (`-1` y `101`) con regla de error:** comprobar cómo responde la clase cuando se incumple el rango `[0, 100]` bajo la regla de provocar `ValueError`.
* *Utilidad:* contrasta el comportamiento frente a límites inválidos y ayuda a detectar discrepancias entre el diseño esperado y la implementación.


4. **Volumen de tipo incorrecto (`"50"`, `True`, flotantes):** probar entradas que no son un entero estándar.
* *Utilidad:* en Python `bool` es subclase de `int`, por lo que `True` puede colarse si no se controla explícitamente; estas pruebas previenen errores sutiles de tipo.


5. **Intento de modificar el estado directamente:** intentar asignar un valor a la propiedad pública de estado.
* *Utilidad:* verifica que el estado solo pueda cambiarse a través de los métodos previstos.



### Posibles errores detectados en las pruebas y en el código

* **Aserciones débiles o contradictorias con las reglas:** por ejemplo, comprobar `altavoz.volumen != ""` no verifica el valor ni el rango, y esperar `100` o `0` tras asignar `101` o `-1` (o capturar excepciones internamente e imprimir mensajes en lugar de propagar `ValueError`) refleja una lógica distinta a lanzar `ValueError` ante datos inválidos.
* **Error de sintaxis en la comprobación de tipos de la clase:** en `isinstance(new_volumen, bool, str, float)`, el segundo argumento de `isinstance` debe ser un tipo o una tupla de tipos `(bool, str, float)`, no múltiples argumentos posicionales.

---

## 3. Ejecución de `pytest`
Cuando se ejecuta `uv run pytest` desde la raíz del proyecto, la salida permite analizar:

* **Número total de pruebas ejecutadas:** cuántas funciones `test` dentro de archivos `test_*.py` ha recolectado y corrido `pytest`.
* **Pruebas superadas y fallidas:** el resumen final indica cuántas pasaron (`passed`), cuántas fallaron (`failed`) o tuvieron errores de ejecución (`error`).
* **Información ante un fallo:** `pytest` muestra el nombre de la prueba, la línea exacta donde falló la aserción o se produjo la excepción, los valores comparados en el `assert` y la traza (`traceback`) del error.

---

## 4. Experimento de prueba de robustez (fallo deliberado)

El experimento consiste en ejecutar la batería completa, introducir un cambio intencional en la clase `Altavoz` (por ejemplo, alterar el estado inicial a encendido o modificar una validación) y volver a ejecutar `pytest`:

* **Qué se busca observar:** qué pruebas dejan de pasar tras la modificación y cuáles siguen pasando.
* **Qué permite detectar este fallo:** evidencia si las pruebas cubren realmente esa regla. Si una prueba falla al romper el requisito, demuestra utilidad como red de seguridad frente a regresiones; si ninguna prueba falla tras alterar una regla, indica un hueco de cobertura que conviene reforzar.

---