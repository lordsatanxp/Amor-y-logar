# Amor y logaritmos — material complementario

Este repositorio contiene:
- `index.html`: calculadora web (sin instalar nada).
- `amor_y_logaritmos.py`: versión para ejecutar con Python.
- `requirements.txt`: dependencias (vacío porque el script base usa solo la biblioteca estándar).

## Calculadora web
Abre `index.html` en tu navegador o publícalo gratis con GitHub Pages:
1. Crea un repositorio público en GitHub, por ejemplo `amor-y-logaritmos`.
2. Sube `index.html` a la raíz del repositorio.
3. En GitHub entra a **Settings → Pages**.
4. En **Build and deployment**, selecciona **Deploy from a branch**.
5. Selecciona la rama `main` y la carpeta `/ (root)`, guarda.
6. GitHub te dará una dirección similar a `https://TU-USUARIO.github.io/amor-y-logaritmos/`.

## Ejecutar el archivo Python
Necesitas Python 3.9 o posterior. Descarga `amor_y_logaritmos.py` y ejecútalo desde una terminal:

```bash
python amor_y_logaritmos.py
```

También puedes pasar los datos directamente:

```bash
python amor_y_logaritmos.py --a 18 --b 23 --edad 40
```

Para exportar una tabla JSON:

```bash
python amor_y_logaritmos.py --a 18 --b 23 --edad 40 --json
```

En algunos equipos el comando puede ser `python3` en lugar de `python`.

## Modelo
- `k = ((b/a) - 1) / ln(a)`
- `U(x) = x(1 + k ln(x))`
- `L(x) = max(18, x / (1 + k ln(x)))`

El límite inferior es una aproximación y no la inversa exacta de la función superior. El modelo es exploratorio y no constituye una regla científica ni un criterio ético para evaluar relaciones.

## Licencia
Elige y añade una licencia antes de permitir reutilización del código. Si quieres permitir uso, modificación y redistribución con atribución, puedes usar MIT y añadir el texto oficial de esa licencia.
