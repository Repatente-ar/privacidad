# Diccionario del juego de palabras

- `words.json`: `common` (palabras comunes, ordenadas por frecuencia; son las "palabras posibles" y las pistas) y `valid` (otras palabras que se aceptan). Formas sin tildes salvo en `common`, que conserva la forma para mostrar.
- `blocked.json`: palabras que nunca se aceptan ni se muestran (groserías, insultos, términos sexuales y discriminatorios). Ya están sacadas de `words.json`; la app además rechaza cualquier palabra de esta lista al escribirla.
- `blocklist_es.py`: la lista base y cómo se generan plurales, femeninos y conjugaciones. Para agregar o sacar una palabra, editar ahí y volver a correr `build_dict2.py`.
- `build_dict2.py`: arma `words.json` con `wordfreq` (frecuencias), `an-array-of-spanish-words` y el diccionario de LibreOffice `dictionary-es` (vía `spylls`).

Licencias: ver `AVISOS.md` (wordfreq CC BY-SA 4.0 verificado; an-array-of-spanish-words MIT; dictionary-es se usa bajo MPL 1.1).

Ojo: cambiar el diccionario puede cambiar qué patente del día sale (el sorteo cuenta palabras posibles).
