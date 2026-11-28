"""Contenido del curso «LLMOps · Edición esencial».

Cada módulo vive en modulos/mNN.py y expone un diccionario MODULE.
Este archivo los reúne y añade los metadatos del curso y el glosario.
"""

from modulos import m01, m02, m03, m04, m05, m06, m07

MODULES = [
    m01.MODULE,
    m02.MODULE,
    m03.MODULE,
    m04.MODULE,
    m05.MODULE,
    m06.MODULE,
    m07.MODULE,
]

COURSE = {
    "title": "LLMOps",
    "brand": "LLMO",
    "subtitle": "Gestionar modelos de lenguaje en producción · Edición esencial",
    "tagline": "De la demo a la operación",
    "description": (
        "Edición esencial en español de «LLMOps: Managing Large Language Models in Production», "
        "de Abi Aryan: fundamentos de los modelos de lenguaje, el marco operativo, aplicaciones, "
        "datos y contexto, evaluación, inferencia, coste, seguridad y gobierno, con texto y diagramas originales."
    ),
    "book": "LLMOps: Managing Large Language Models in Production",
    "author": "Abi Aryan",
    "pdf": "LLMOps-Esencial.pdf",
    "year": "2025",
}

# Glosario: (término, definición breve, id de lección donde se desarrolla)
GLOSARIO = [
    ("Adaptación al dominio", "Conjunto de técnicas que ajustan un modelo general a un vocabulario, formato o conducta específicos.", "llmopsm4l3"),
    ("Agente", "Sistema que interpreta un objetivo, decide pasos y actúa con herramientas, con cierto grado de autonomía.", "llmopsm3l3"),
    ("Alineación", "Proceso de ajustar el comportamiento del modelo a las intenciones, valores y políticas de la organización.", "llmopsm7l2"),
    ("Alucinación", "Afirmación plausible pero no respaldada por los datos, el contexto o las fuentes disponibles.", "llmopsm5l1"),
    ("Anonimización", "Transformación de datos para impedir la identificación de personas sin destruir por completo su utilidad.", "llmopsm7l2"),
    ("Arquitectura decoder-only", "Modelo que genera tokens de forma autorregresiva y se usa en asistentes y generación de texto.", "llmopsm1l2"),
    ("Arquitectura encoder-decoder", "Modelo que separa la comprensión de la entrada y la generación de una secuencia de salida.", "llmopsm1l2"),
    ("Arquitectura encoder-only", "Modelo que lee la secuencia completa y produce representaciones para clasificar, buscar o medir similitud.", "llmopsm1l2"),
    ("Atención", "Mecanismo que pondera la relevancia de cada token respecto a los demás para construir su representación.", "llmopsm1l1"),
    ("Autoescalado", "Ajuste automático de réplicas o recursos según la carga, la cola o la latencia objetivo.", "llmopsm6l2"),
    ("Benchmark", "Prueba estandarizada que compara modelos en una tarea concreta, útil como filtro pero no como decisión.", "llmopsm1l3"),
    ("BLEU", "Métrica de traducción basada en solapamiento de n-gramas que no captura verdad, utilidad ni seguridad.", "llmopsm5l1"),
    ("Búsqueda híbrida", "Recuperación que combina señales léxicas y semánticas para cubrir términos exactos y paráfrasis.", "llmopsm4l2"),
    ("Caché", "Almacenamiento de respuestas o prefijos procesados para evitar repetir trabajo y reducir latencia y coste.", "llmopsm6l1"),
    ("Calidad de datos", "Grado en que el corpus es correcto, representativo, actualizado y apto para la tarea.", "llmopsm4l1"),
    ("Capacidad", "Recursos de cómputo, memoria y concurrencia disponibles para atender la demanda de inferencia.", "llmopsm6l3"),
    ("Chunking", "División de documentos en fragmentos manejables que se indexan y se recuperan como unidades de evidencia.", "llmopsm4l2"),
    ("Cita", "Referencia explícita al fragmento o documento que respalda una afirmación de la respuesta.", "llmopsm3l1"),
    ("Coste por tarea", "Gasto total necesario para completar una tarea con calidad aceptable, incluidos reintentos y revisión.", "llmopsm6l3"),
    ("Cuantización", "Reducción de la precisión de los pesos para disminuir memoria y acelerar la inferencia.", "llmopsm6l2"),
    ("Datos sintéticos", "Datos generados artificialmente para ampliar cobertura o proteger privacidad, con riesgo de sesgo.", "llmopsm4l1"),
    ("Deduplicación", "Eliminación de documentos o fragmentos repetidos para evitar sesgos y citas de versiones obsoletas.", "llmopsm4l1"),
    ("Deriva de datos", "Cambio en la distribución de las entradas reales respecto a la distribución con la que se diseñó el sistema.", "llmopsm5l3"),
    ("Deriva de modelo", "Cambio de comportamiento del modelo sin cambio de código, por actualización, índice o herramientas.", "llmopsm5l3"),
    ("Destilación", "Entrenamiento de un modelo pequeño para imitar a uno grande y reducir coste y latencia.", "llmopsm6l2"),
    ("Embedding", "Representación vectorial de un texto que permite medir similitud semántica y recuperar documentos.", "llmopsm4l2"),
    ("Enrutamiento", "Asignación de cada petición al modelo o flujo más adecuado según dificultad, riesgo o coste.", "llmopsm6l3"),
    ("Evaluación", "Medición sistemática de la calidad, seguridad y utilidad del sistema con criterios y casos definidos.", "llmopsm5l1"),
    ("Evaluación online", "Medición del comportamiento con usuarios reales mediante experimentos, feedback y muestreo.", "llmopsm5l3"),
    ("Fine-tuning", "Ajuste supervisado del modelo con ejemplos para fijar formato, estilo o conducta.", "llmopsm4l3"),
    ("Fiabilidad", "Capacidad de mantener el servicio disponible y correcto, con errores controlados y rutas de respaldo.", "llmopsm2l2"),
    ("GDPR", "Reglamento europeo de protección de datos que impone minimización, base legal y derechos sobre la información personal.", "llmopsm7l2"),
    ("Gobernanza", "Conjunto de roles, políticas, artefactos y evidencias que permiten operar el sistema de forma responsable.", "llmopsm7l2"),
    ("Grounding", "Práctica de apoyar la respuesta en evidencia recuperada y verificable en lugar de solo en el modelo.", "llmopsm3l1"),
    ("Guardrail", "Control que limita entradas, salidas o acciones para reducir riesgos conocidos.", "llmopsm7l2"),
    ("Herramienta", "Función, API o interfaz que un agente puede invocar para obtener datos o producir efectos.", "llmopsm3l3"),
    ("Índice vectorial", "Estructura que almacena embeddings y permite recuperar los fragmentos más cercanos a una consulta.", "llmopsm4l2"),
    ("Inferencia", "Ejecución del modelo para producir una respuesta a partir de una entrada y un contexto.", "llmopsm6l1"),
    ("Inyección de prompts", "Ataque que introduce instrucciones maliciosas en datos o mensajes para desviar el comportamiento del sistema.", "llmopsm7l2"),
    ("Juez automático", "Modelo que puntúa salidas según una rúbrica; aporta escala pero requiere calibración humana.", "llmopsm5l2"),
    ("KPI", "Indicador clave que conecta la operación técnica con el valor de negocio.", "llmopsm2l2"),
    ("Latencia", "Tiempo transcurrido entre una petición y la respuesta, descompuesto en etapas y percentiles.", "llmopsm6l1"),
    ("Licencia", "Condiciones legales que determinan cómo puede usarse, modificarse o distribuirse un modelo.", "llmopsm1l3"),
    ("LLMOps", "Marco operativo para desplegar, evaluar, monitorizar y gobernar aplicaciones basadas en modelos de lenguaje.", "llmopsm2l1"),
    ("Madurez", "Grado en que la organización tiene documentación, evaluación, controles y procesos verificables.", "llmopsm2l3"),
    ("Memoria", "Mecanismo que conserva información entre pasos o sesiones para personalizar y dar continuidad.", "llmopsm7l3"),
    ("Mezcla de expertos", "Arquitectura que activa solo una parte de los parámetros para cada token y reduce el coste de cómputo.", "llmopsm1l2"),
    ("MLOps", "Marco operativo previo para el ciclo de vida de modelos de machine learning no generativos.", "llmopsm2l1"),
    ("Modelo abierto", "Modelo cuyos pesos pueden descargarse y ejecutarse en infraestructura propia, sujeta a su licencia.", "llmopsm1l3"),
    ("Modelo fundacional", "Arquitectura preentrenada sobre grandes volúmenes de datos que sirve de base para tareas especializadas.", "llmopsm1l1"),
    ("Modelo propietario", "Modelo consumido como servicio gestionado, sin acceso a los pesos ni control directo de la infraestructura.", "llmopsm1l3"),
    ("Observabilidad", "Capacidad de reconstruir qué hizo el sistema, con qué contexto, fuentes, coste y resultado.", "llmopsm7l1"),
    ("PEFT", "Técnica de ajuste parametralmente eficiente que entrena pocos pesos adicionales y conserva el modelo base.", "llmopsm4l3"),
    ("Permisos", "Reglas que determinan qué datos y acciones puede usar cada usuario o componente del sistema.", "llmopsm4l2"),
    ("Prompt del sistema", "Instrucción base que define rol, objetivo, restricciones y formato de salida del modelo.", "llmopsm4l3"),
    ("RAG", "Generación aumentada por recuperación: buscar evidencia relevante y usarla como contexto antes de responder.", "llmopsm3l1"),
    ("Red teaming", "Ataque deliberado y continuo al sistema para descubrir fallos de seguridad antes que un adversario.", "llmopsm5l3"),
    ("Reranking", "Reordenación de los candidatos recuperados con un modelo más costoso para priorizar la evidencia útil.", "llmopsm4l2"),
    ("Respuesta fundamentada", "Respuesta cuyas afirmaciones se apoyan en evidencia recuperada y trazable.", "llmopsm3l1"),
    ("Robustez", "Capacidad de mantener el rendimiento ante deriva, actualizaciones y cambios del entorno.", "llmopsm2l2"),
    ("Seguridad", "Conjunto de medidas que impiden usos dañinos, filtraciones y acciones no autorizadas.", "llmopsm2l2"),
    ("Sesgo", "Tendencia sistemática del modelo o de los datos a favorecer o perjudicar ciertos grupos o respuestas.", "llmopsm5l3"),
    ("SLA", "Acuerdo formal con el cliente que fija el nivel de servicio y las consecuencias de incumplirlo.", "llmopsm2l2"),
    ("SLO", "Objetivo interno y medible que define el nivel de servicio que el equipo se compromete a sostener.", "llmopsm2l2"),
    ("Token", "Unidad mínima de texto que el modelo procesa y que determina coste, latencia y límites de contexto.", "llmopsm1l1"),
    ("Tokenizador", "Componente que convierte texto en tokens y viceversa según las reglas del modelo.", "llmopsm1l1"),
    ("Transformador", "Arquitectura basada en autoatención que procesa secuencias en paralelo y captura dependencias largas.", "llmopsm1l1"),
    ("Ventana de contexto", "Cantidad máxima de tokens que el modelo puede considerar en una sola llamada.", "llmopsm1l1"),
]
