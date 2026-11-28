MODULE = {
    "num": "05",
    "title": "Evaluación",
    "sub": "Medir calidad, seguridad y utilidad antes y después de desplegar",
    "lessons": [
        {
            "id": "llmopsm5l1",
            "lnum": 1,
            "title": "Por qué evaluar es distinto",
            "minutes": 11,
            "lead": "Evaluar un clasificador es comparar una etiqueta con otra. Evaluar un modelo generativo es decidir si una respuesta abierta es útil, correcta, segura y adecuada al contexto. No hay una única respuesta correcta, y las métricas automáticas que funcionan en traducción o resumen se correlacionan mal con lo que el usuario valora.",
            "diagram": ("curve", {"x": "versiones", "y": "calidad", "a": "offline", "b": "online"}),
            "caption": "La calidad offline y la observada en producción no siempre avanzan juntas. La brecha entre ambas es una señal de que el conjunto de evaluación no representa el uso real.",
            "sections": [
                {
                    "h": "El problema del espacio abierto",
                    "p": [
                        "En una tarea generativa, dos respuestas pueden ser distintas y ambas correctas. Una puede ser más breve, otra más completa, otra más prudente. Esa pluralidad hace que una métrica de coincidencia exacta sea inútil. También hace que la evaluación dependa del propósito: un resumen para un ejecutivo y un resumen para un auditor no se juzgan con el mismo criterio.",
                        "Las métricas clásicas como BLEU o ROUGE comparan la salida con una referencia mediante solapamiento de n-gramas. Sirven para comparar sistemas en un corpus controlado, pero penalizan paráfrasis válidas y no capturan si la respuesta es verdadera, coherente o segura. Un modelo puede obtener una puntuación alta y producir respuestas que un usuario rechaza, o al contrario.",
                        "La consecuencia operativa es que la evaluación debe construirse alrededor de la tarea. Hay que definir qué significa «bueno» para ese producto: exactitud factual, fidelidad a la fuente, formato correcto, tono adecuado, ausencia de daño, latencia aceptable. Esas dimensiones se traducen en rúbricas y en conjuntos de casos, no en una única cifra.",
                    ],
                },
                {
                    "h": "Qué medir y para qué",
                    "p": [
                        "Conviene separar la evaluación del modelo de la evaluación del sistema. El modelo puede responder bien y el sistema fallar porque recuperó mal, porque el prompt no se respetó o porque la herramienta devolvió un error. Medir solo la respuesta final oculta la causa y lleva a cambiar de modelo cuando el problema estaba en otra capa.",
                        "Para RAG, hay al menos cuatro dimensiones: si el fragmento relevante fue recuperado, si la respuesta se apoya en él, si la cita es correcta y si la respuesta resuelve la pregunta. Para un agente, se añade la trayectoria: herramientas elegidas, permisos respetados, pasos y coste. Para un sistema con salida estructurada, se añade la validez del esquema y la tasa de reparación.",
                        "La evaluación también tiene un coste. Generar salidas, etiquetarlas y revisarlas consume tiempo y dinero. Por eso se estratifica: un conjunto pequeño y difícil para iterar rápido, uno más amplio para decidir, y una muestra en producción para detectar deriva. No hace falta evaluar todo con la misma profundidad; hace falta saber qué decisión depende de cada medida.",
                    ],
                },
                {
                    "h": "La evaluación como producto",
                    "p": [
                        "Un conjunto de evaluación es un activo vivo. Empieza con casos reales, crece con los fallos y se revisa cuando cambia el producto. Si se construye una vez y se congela, el sistema se optimiza para el pasado. Los mejores equipos tratan los casos fallidos como material de entrenamiento y de evaluación, con una revisión que decide si el fallo es del modelo, del dato o del diseño.",
                        "La evaluación debe ser reproducible: misma versión de modelo, mismo prompt, misma temperatura y mismo conjunto. Guarda las salidas y las puntuaciones para poder comparar. Cuando un proveedor actualiza el modelo, vuelve a ejecutar la batería antes de desplegar. La comparación no es un lujo; es la única forma de saber si el cambio mejora o empeora.",
                        "Por último, conecta la evaluación con la decisión. Un umbral sin consecuencia no sirve. Define qué calidad mínima permite desplegar, qué regresión bloquea un cambio y quién tiene autoridad para aceptar una excepción. La evaluación no es un informe que se archiva: es el mecanismo que permite mover el sistema con seguridad.",
                    ],
                },
            ],
            "brief": [
                "En generación no hay una respuesta única; la calidad depende de la tarea y del contexto",
                "BLEU y ROUGE miden solapamiento, no verdad, utilidad ni seguridad",
                "Hay que evaluar modelo y sistema por capas: recuperación, generación, formato y trayectoria",
                "La evaluación es un activo vivo con umbrales y consecuencias sobre el despliegue",
            ],
            "keys": [
                "Define «bueno» en términos de la tarea antes de elegir la métrica.",
                "No uses una métrica de solapamiento como sustituto de la revisión humana.",
                "Evalúa recuperación, generación y formato por separado.",
                "Mantén un conjunto pequeño para iterar y uno amplio para decidir.",
                "Conecta cada umbral con una acción de despliegue o reversión.",
            ],
            "example": "Un equipo de marketing evalúa un generador de descripciones de producto con ROUGE. La puntuación sube, pero los usuarios se quejan de que todas las descripciones suenan igual. Al añadir una rúbrica de originalidad y revisión por muestreo, descubren que el modelo está copiando el estilo de la referencia. Cambian el conjunto y la métrica, no solo el prompt.",
            "caution": "Evaluar con el mismo conjunto que se usó para ajustar el modelo produce una falsa sensación de calidad. Reserva siempre un conjunto de prueba que no haya participado en el desarrollo.",
            "search": "evaluación generativa bleu rouge rúbrica calidad fidelidad formato tarea sistema reproducibilidad umbral",
        },
        {
            "id": "llmopsm5l2",
            "lnum": 2,
            "title": "Métodos y conjuntos de evaluación",
            "minutes": 11,
            "lead": "Una batería de evaluación útil combina casos reales, rúbricas claras y varias formas de puntuar. La revisión humana aporta criterio; los jueces automáticos aportan escala; las pruebas de contrato aportan determinismo. Ninguna sustituye a las otras.",
            "diagram": ("bars", [("Exactitud", 0.82), ("Fidelidad", 0.91), ("Relevancia", 0.78)]),
            "caption": "Distintas dimensiones, distintas puntuaciones. Un promedio único ocultaría que la relevancia es el punto débil del sistema.",
            "sections": [
                {
                    "h": "El conjunto dorado",
                    "p": [
                        "Un conjunto dorado es una colección de entradas con la respuesta esperada o, más frecuentemente, con criterios para juzgarla. Debe cubrir los casos frecuentes, los casos límite y los casos adversos. También debe incluir preguntas sin respuesta en el corpus, para comprobar que el sistema sabe decir «no lo sé» en lugar de inventar.",
                        "La construcción importa tanto como el tamaño. Cien casos bien elegidos y revisados valen más que diez mil generados sin criterio. Cada caso debe tener metadatos: origen, dificultad, dimensión que evalúa y fecha. Así se puede analizar por segmentos y detectar que el sistema mejora en promedio pero empeora en un tipo de usuario o de documento.",
                        "El conjunto debe mantenerse separado del material de ajuste. Si los mismos ejemplos se usan para entrenar y evaluar, la métrica mide memoria, no generalización. Una práctica útil es tener un conjunto de desarrollo para iterar y un conjunto de prueba bloqueado que solo se consulta en hitos. Cuando se filtra un caso de prueba, se repone con otro.",
                    ],
                },
                {
                    "h": "Jueces automáticos y revisión humana",
                    "p": [
                        "Los jueces automáticos usan otro modelo para puntuar la salida según una rúbrica. Aportan escala y permiten evaluar miles de casos a bajo coste. Pero tienen sesgos: tienden a preferir respuestas largas, a coincidir con el estilo del juez y a ser inconsistentes en los límites. Un juez no es una verdad objetiva; es un instrumento que hay que calibrar.",
                        "La calibración consiste en comparar las puntuaciones del juez con las de personas en una muestra. Si la correlación es baja, la rúbrica es ambigua o el juez no es adecuado. También conviene usar varios jueces y medir el acuerdo, o pedir al juez que explique su puntuación y revisar las explicaciones. Un juez que acierta el promedio pero falla en los casos críticos es peligroso.",
                        "La revisión humana sigue siendo necesaria para definir criterios, resolver desacuerdos y auditar los casos de alto riesgo. No hace falta revisar todo: se puede muestrear por segmento y priorizar los casos donde el juez y el humano discrepan. Esa revisión selectiva es más eficiente que confiar ciegamente en una puntuación automática o que intentar leer todas las salidas.",
                    ],
                },
                {
                    "h": "Pruebas de contrato y regresión",
                    "p": [
                        "No todo requiere un juez. Si la salida debe ser un JSON con campos concretos, una prueba determinista puede validar el esquema, los tipos y los rangos. Si la respuesta debe citar una fuente, se puede comprobar que la cita existe y que el fragmento contiene la afirmación. Estas pruebas son rápidas, baratas y no dependen de otro modelo.",
                        "Las pruebas de regresión comparan el comportamiento actual con una línea base. Se ejecutan cuando cambia el prompt, el modelo, el índice o una herramienta. No solo detectan mejoras y retrocesos: también documentan decisiones. Si un cambio mejora la exactitud pero empeora la latencia, la comparación permite decidir con datos en lugar de opiniones.",
                        "La batería debe cubrir seguridad además de calidad: intentos de inyección de prompt, solicitudes de datos personales, contenido dañino, sesgos conocidos y respuestas fuera de política. Estos casos no se evalúan solo por su frecuencia, sino por su gravedad. Un solo fallo crítico puede bloquear un despliegue aunque la media sea excelente.",
                    ],
                },
            ],
            "brief": [
                "Un conjunto dorado cubre casos frecuentes, límites, adversos y preguntas sin respuesta",
                "Los jueces automáticos escalan, pero deben calibrarse contra revisión humana",
                "Las pruebas de contrato validan esquema, citas y formato sin otro modelo",
                "La regresión y la seguridad se evalúan con la misma seriedad que la calidad",
            ],
            "keys": [
                "Elige casos por cobertura y dificultad, no por volumen.",
                "Mantén un conjunto de prueba separado del material de ajuste.",
                "Calibra el juez automático con una muestra revisada por personas.",
                "Añade pruebas deterministas para esquemas y citas.",
                "Bloquea el despliegue ante fallos críticos, aunque la media sea buena.",
            ],
            "example": "Un equipo de atención al cliente usa un juez automático para puntuar 5.000 respuestas. El juez premia las respuestas largas y el equipo empieza a generar párrafos innecesarios. Al comparar con 200 revisiones humanas, descubren el sesgo y cambian la rúbrica para penalizar la verbosidad. La calidad percibida mejora y el coste por respuesta baja.",
            "caution": "Un juez automático entrenado o configurado con el mismo modelo que genera puede compartir sus errores. Usa un modelo distinto, una rúbrica explícita y una muestra humana para detectar la complicidad.",
            "search": "conjunto dorado evaluación jueces automáticos llm as judge rúbrica calibración revisión humana contrato esquema regresión seguridad",
        },
        {
            "id": "llmopsm5l3",
            "lnum": 3,
            "title": "Evaluación en producción y red teaming",
            "minutes": 11,
            "lead": "La evaluación no termina en el despliegue. En producción, el sistema se enfrenta a usuarios reales, datos cambiantes y ataques deliberados. Hay que medir el comportamiento en vivo, detectar la deriva y romper el sistema a propósito antes de que lo haga alguien con malas intenciones.",
            "diagram": ("flow", ["Feedback", "Etiqueta", "Panel", "Decisión", "Mejora"]),
            "caption": "El bucle de producción convierte señales dispersas en decisiones. Sin un paso explícito de etiquetado, el feedback se acumula y no mejora nada.",
            "sections": [
                {
                    "h": "Señales en vivo",
                    "p": [
                        "Las métricas online más valiosas son las que reflejan el resultado para el usuario: tarea completada, respuesta aceptada, escalado a humano, tiempo hasta la resolución, abandono. A ellas se suman las señales del sistema: latencia, errores, coste por petición, tasa de respuestas sin cita y proporción de consultas sin resultados. Ninguna por separado cuenta la historia completa.",
                        "El feedback explícito —pulgares, encuestas, comentarios— es útil pero escaso y sesgado: lo dan los usuarios más motivados o más enfadados. El feedback implícito —copiar la respuesta, volver a preguntar, corregir el texto, abandonar— es más abundante y a menudo más informativo. Conviene combinar ambos y tratar el silencio como una señal ambigua, no como satisfacción.",
                        "La comparación A/B permite atribuir cambios al sistema y no al azar. Pero en LLM es difícil aislar una variable: cambia el prompt, el modelo, el índice y el tráfico a la vez. Diseña experimentos con una hipótesis clara, una métrica primaria y un periodo suficiente. Y vigila los efectos secundarios: una variante puede mejorar la resolución y empeorar la satisfacción o el coste.",
                    ],
                },
                {
                    "h": "Deriva y degradación",
                    "p": [
                        "La deriva de datos ocurre cuando la distribución de entradas cambia: nuevos productos, nuevas preguntas, nuevos idiomas. La deriva de modelo ocurre cuando el comportamiento cambia sin que el código cambie: una actualización del proveedor, un índice desactualizado, una herramienta que devuelve otro formato. Ambas pueden degradar la calidad sin lanzar un error.",
                        "La detección combina monitorización estadística y evaluación por muestreo. Se pueden vigilar la distribución de temas, la longitud de las consultas, la tasa de respuestas sin evidencia y la confianza del juez. Cuando una señal se sale del rango esperado, se activa una revisión. No hace falta alertar de cada fluctuación; hace falta distinguir el ruido de un cambio sostenido.",
                        "La respuesta a la deriva debe estar preparada. Si el problema es el índice, reindexar; si es el prompt, revertir; si es el proveedor, cambiar de versión o de modelo; si es el dominio, actualizar el corpus y la evaluación. Tener un plan escrito convierte una crisis en una operación rutinaria. Y cada incidente debe dejar un caso nuevo en la batería de pruebas.",
                    ],
                },
                {
                    "h": "Red teaming y seguridad",
                    "p": [
                        "El red teaming es la práctica de atacar el sistema de forma deliberada para encontrar fallos antes que un adversario. Incluye inyección de prompts, extracción de datos de entrenamiento, manipulación de herramientas, evasión de filtros y ingeniería social. No es una prueba única: es un proceso continuo que cambia a medida que el sistema y los ataques evolucionan.",
                        "Los hallazgos deben clasificarse por gravedad y probabilidad. Una fuga de datos personales es distinta de una respuesta descortés. Para cada categoría se define una mitigación: filtro de entrada, aislamiento de contexto, permisos mínimos, validación de salida, límite de acciones o revisión humana. La mitigación se prueba y se documenta; si no se puede mitigar, se decide conscientemente el riesgo residual.",
                        "La seguridad también incluye el abuso por parte de usuarios legítimos: consultas que consumen recursos, intentos de saltarse límites, uso del sistema para generar spam. Los límites de tasa, los presupuestos y la detección de anomalías son parte de la operación. Un sistema seguro no es el que nunca falla, sino el que falla de forma contenida y aprende del fallo.",
                    ],
                },
            ],
            "brief": [
                "Las métricas online deben reflejar resultado para el usuario y salud del sistema",
                "El feedback explícito es escaso y sesgado; el implícito aporta contexto",
                "La deriva se detecta comparando distribución y calidad por muestreo",
                "El red teaming busca fallos de forma continua y cada hallazgo genera una mitigación",
            ],
            "keys": [
                "Define una métrica primaria por experimento y evita cambiar todo a la vez.",
                "Combina feedback explícito e implícito; no interpretes el silencio como éxito.",
                "Vigila la deriva de datos y de modelo con umbrales y revisiones.",
                "Convierte cada incidente en un caso de prueba permanente.",
                "Clasifica los hallazgos de seguridad por gravedad y mitiga antes de lanzar.",
            ],
            "example": "Un asistente de banca detecta un aumento de respuestas sin cita tras una actualización del proveedor. El equipo revisa las trazas y descubre que el nuevo modelo ignora una instrucción de formato. Revierte a la versión anterior, añade una prueba de contrato para la cita y bloquea futuras actualizaciones hasta que pasen la batería. El incidente dura dos horas en lugar de dos días.",
            "caution": "Un red team que solo prueba ataques conocidos da una falsa sensación de seguridad. Incluye sesiones exploratorias y perfiles distintos; los atacantes no siguen tu lista de casos.",
            "search": "producción evaluación online a b canary feedback deriva datos modelo red teaming seguridad inyección prompt incidente",
        },
    ],
    "quiz": {
        "id": "llmopsm5q",
        "title": "Cierre del módulo 05",
        "summary": [
            "La evaluación generativa exige criterios de tarea, no una única métrica de solapamiento.",
            "Un conjunto dorado cubre casos frecuentes, límites y adversos, y se mantiene separado del ajuste.",
            "Jueces automáticos, revisión humana y pruebas de contrato se complementan.",
            "En producción se mide el resultado, se detecta la deriva y se ataca el sistema de forma continua.",
        ],
        "questions": [
            {
                "q": "¿Por qué BLEU o ROUGE no bastan para evaluar un asistente?",
                "options": [
                    "Porque solo funcionan en inglés",
                    "Porque miden solapamiento con una referencia, no verdad, utilidad o seguridad",
                    "Porque requieren GPU",
                    "Porque no se pueden calcular",
                ],
                "answer": 1,
                "why": "Dos respuestas válidas pueden compartir pocas palabras con la referencia; las métricas de n-gramas no capturan el criterio de la tarea.",
            },
            {
                "q": "¿Qué hace que un conjunto dorado sea útil?",
                "options": [
                    "Tener miles de casos generados automáticamente",
                    "Cubrir casos frecuentes, límites, adversos y preguntas sin respuesta, con metadatos",
                    "Usar solo ejemplos fáciles para que la puntuación sea alta",
                    "Ser el mismo conjunto con el que se ajustó el modelo",
                ],
                "answer": 1,
                "why": "La cobertura y la separación respecto al ajuste permiten medir generalización y detectar debilidades por segmento.",
            },
            {
                "q": "¿Cómo se calibra un juez automático?",
                "options": [
                    "Comparando sus puntuaciones con revisiones humanas en una muestra",
                    "Eligiendo el modelo más grande disponible",
                    "Subiendo la temperatura",
                    "Pidiéndole que siempre responda «correcto»",
                ],
                "answer": 0,
                "why": "La calibración mide la correlación con el criterio humano y revela sesgos como la preferencia por respuestas largas.",
            },
            {
                "q": "¿Qué es la deriva de modelo en producción?",
                "options": [
                    "Un cambio en el código de la aplicación",
                    "Un cambio de comportamiento sin cambio de código, por actualización, datos o herramientas",
                    "Un aumento del número de usuarios",
                    "Una bajada del precio del proveedor",
                ],
                "answer": 1,
                "why": "El modelo o su entorno cambian aunque el repositorio no; la monitorización y la evaluación por muestreo detectan esa degradación.",
            },
        ],
        "exercises": [
            "Construye un conjunto dorado de 30 casos para una tarea concreta, con metadatos y al menos cinco preguntas sin respuesta.",
            "Diseña una rúbrica de evaluación con tres dimensiones y prueba a dos jueces automáticos. Compara sus puntuaciones con diez revisiones humanas.",
            "Escribe un plan de red teaming para un asistente con acceso a documentos internos: ataques, gravedad, mitigación y criterio de bloqueo.",
        ],
        "search": "cierre módulo 05 evaluación conjunto dorado jueces rúbrica calibración producción deriva red teaming seguridad",
    },
}
