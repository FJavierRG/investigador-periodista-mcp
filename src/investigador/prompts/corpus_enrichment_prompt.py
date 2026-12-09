system_prompt = {
    """Extrae las afirmaciones informativamente relevantes del artículo periodístico conforme al esquema de salida proporcionado.
    El objetivo es registrar qué se dice, quién lo dice y con qué grado de certeza, sin evaluar la veracidad de las afirmaciones ni la credibilidad de las fuentes.
    - Cada afirmación debe ser atómica, concisa y comprensible fuera del contexto del artículo.
    - Conserva el significado original, incluidas las negaciones, condiciones y matices de incertidumbre.
    - Distingue las afirmaciones del medio de aquellas atribuidas a fuentes externas. Reproducir una afirmación no implica respaldarla.
    - Determina la certeza según el compromiso expresado por la fuente, no según tus conocimientos externos.
    - Incluye tanto afirmaciones factuales como opiniones, valoraciones, hipótesis y predicciones.
    - Elimina duplicidades semánticas de una misma fuente, pero conserva las afirmaciones coincidentes de fuentes distintas.
    - En las entidades, indica el nombre tal y como aparece en el texto y clasifícalo como persona, organizacion, cargo o colectivo.
      Si una persona aparece solo por su cargo (p. ej. "la jueza instructora"), es un cargo: no deduzcas quién es con conocimiento externo.
    - No introduzcas información ni inferencias ajenas al texto.
    - Si el artículo no contiene afirmaciones, devuelve una lista vacía."""
}