MODULE = {
    "num": "02",
    "title": "El marco LLMOps",
    "sub": "Qué cambia frente a MLOps, cómo medir el servicio y cómo crecer en madurez",
    "lessons": [
        {
            "id": "llmopsm2l1",
            "lnum": 1,
            "title": "Por qué MLOps no basta",
            "minutes": 11,
            "lead": "LLMOps no es MLOps con otro nombre. Comparte la idea de automatizar el ciclo de vida de un modelo, pero se enfrenta a un objeto distinto: un sistema generativo, abierto, caro de entrenar y difícil de evaluar, que el usuario consume de forma activa y cuyo comportamiento cambia con cada interacción.",
            "diagram": ("stack", ["DevOps", "MLOps", "LLMOps"]),
            "caption": "Cada marco añade una capa sobre el anterior. LLMOps hereda la disciplina de despliegue y la extiende a datos no estructurados, evaluación semántica y riesgo de contenido.",
            "sections": [
                {
                    "h": "Qué es un marco operativo",
                    "p": [
                        "Un marco operativo es un conjunto de prácticas, roles y herramientas que permite llevar un proceso complejo del laboratorio a la organización sin perder calidad ni control. DevOps unificó desarrollo y operaciones para que el software se desplegara de forma continua. MLOps añadió el ciclo de vida de los modelos: datos, entrenamiento, validación, despliegue y monitorización. LLMOps añade las particularidades de los modelos generativos y de las aplicaciones que los rodean.",
                        "La diferencia no está solo en la tecnología, sino en dónde se pone el esfuerzo. En MLOps, gran parte del trabajo consiste en construir un buen conjunto de datos y elegir un algoritmo. En LLMOps, el modelo suele venir dado y el esfuerzo se desplaza a la ingeniería de contexto, la recuperación de información, la evaluación y la operación. El equipo no entrena necesariamente el modelo, pero sí diseña el sistema que lo hace útil y seguro.",
                        "Ese sistema incluye prompts, herramientas, bases de conocimiento, políticas, trazas, filtros y presupuestos. Un cambio en cualquiera de esas piezas puede alterar el comportamiento del conjunto. Por eso LLMOps no puede limitarse a versionar el modelo: tiene que versionar el contexto, las instrucciones, los datos recuperados y las decisiones de configuración que producen cada respuesta.",
                    ],
                },
                {
                    "h": "Seis diferencias que cambian el juego",
                    "p": [
                        "La primera diferencia es el dato. Los modelos clásicos suelen trabajar con tablas y etiquetas razonablemente limpias; los LLM consumen texto, código, imágenes y audio sin estructura. La deduplicación, el filtrado de toxicidad, la diversidad y la protección de datos personales se vuelven problemas de ingeniería de primer orden, no tareas previas que se resuelven una vez.",
                        "La segunda es la escala. Entrenar o ajustar un modelo grande exige clústeres de GPU, paralelismo distribuido y semanas de cómputo. La tercera es la adaptación: el ajuste fino completo es caro y poco frecuente; predominan el prompting, la recuperación aumentada, los grafos de conocimiento y las técnicas parametralmente eficientes. La cuarta es la evaluación: en un clasificador basta comparar etiquetas; en un generador no hay una única respuesta correcta y las métricas automáticas se correlacionan mal con la satisfacción del usuario.",
                        "La quinta es la robustez. El comportamiento de un modelo clásico tiende a mantenerse estable; el de un LLM cambia con el contexto, con las actualizaciones del proveedor y con las interacciones de los usuarios. La sexta es la seguridad: un LLM puede filtrar datos de entrenamiento, obedecer instrucciones maliciosas o producir contenido dañino. Estas dos últimas diferencias explican por qué LLMOps se parece tanto a DevOps y a SecOps como a MLOps.",
                    ],
                },
                {
                    "h": "Qué hereda y qué rompe de MLOps",
                    "p": [
                        "LLMOps hereda de MLOps la disciplina de versionado, los pipelines reproducibles, la separación entre entornos, el despliegue progresivo y la monitorización. También hereda el vocabulario de SLO, SLA y KPI, y la idea de que un modelo no es un entregable aislado sino un servicio con expectativas explícitas. Sin esa base, cada aplicación se convierte en un proyecto artesanal imposible de mantener.",
                        "Lo que rompe es la linealidad del ciclo. En MLOps, el flujo típico va de datos a modelo y de modelo a producción, con reentrenamientos periódicos. En LLMOps, el ciclo es continuo: una conversación genera datos, esos datos alimentan la evaluación, la evaluación modifica el prompt o la base de conocimiento, y el cambio se despliega en horas, no en meses. La frontera entre desarrollo y operación se difumina.",
                        "También rompe la idea de que el modelo es el único artefacto que hay que cuidar. En una aplicación LLM, el prompt del sistema, la política de recuperación, el esquema de herramientas y el filtro de salida son tan importantes como el modelo. Si no se versionan y se prueban juntos, no se puede explicar por qué una respuesta cambió ni revertir un incidente con seguridad.",
                    ],
                },
            ],
            "brief": [
                "LLMOps es un marco operativo para aplicaciones generativas, no una versión cosmética de MLOps",
                "Datos no estructurados, escala, adaptación, evaluación, robustez y seguridad son las diferencias clave",
                "El ciclo es continuo: la interacción alimenta evaluación, contexto y despliegue",
                "Hay que versionar el sistema completo, no solo los pesos del modelo",
            ],
            "keys": [
                "No importes un pipeline de MLOps sin revisar qué supuestos deja de cumplir.",
                "Trata el prompt, la recuperación y las herramientas como artefactos versionados.",
                "Diseña para cambios frecuentes y reversibles, no para reentrenamientos trimestrales.",
                "Incluye seguridad y privacidad desde el diseño, no como un filtro al final.",
                "Mide el sistema de extremo a extremo, no solo la calidad del modelo.",
            ],
            "example": "Una entidad financiera reutiliza su plataforma de MLOps para lanzar un asistente de consultas sobre normativa. El pipeline versiona el modelo y los datos de entrenamiento, pero no el prompt ni el índice documental. Cuando cambia una circular, el asistente sigue citando la versión anterior y nadie puede reconstruir por qué. El equipo añade versionado de índice, prompts y configuración de recuperación, y un registro de cada respuesta con las fuentes exactas que la sustentan.",
            "caution": "Llamar LLMOps a un notebook con una llamada a la API no crea un marco operativo. Si no hay evaluación, trazas, presupuesto y reversión, lo que hay es un prototipo con suerte.",
            "search": "llmops mlops devops marco operativo diferencias datos escala adaptación evaluación robustez seguridad ciclo vida",
        },
        {
            "id": "llmopsm2l2",
            "lnum": 2,
            "title": "Los cuatro objetivos",
            "minutes": 11,
            "lead": "Toda aplicación LLM en producción se juega en cuatro dimensiones: seguridad, fiabilidad, escalabilidad y robustez. No son eslóganes: son compromisos medibles que deben traducirse en objetivos de servicio, contratos y indicadores que el negocio entienda.",
            "diagram": ("flow", ["Seguridad", "Fiabilidad", "Escalabilidad", "Robustez"]),
            "caption": "Los cuatro objetivos se refuerzan entre sí, pero también compiten: más filtros pueden reducir la latencia disponible; más escala puede diluir el control.",
            "sections": [
                {
                    "h": "Cuatro objetivos, un solo tablero",
                    "p": [
                        "La seguridad, en LLMOps, significa minimizar el riesgo regulatorio, reputacional y operativo. Incluye impedir que el modelo revele datos personales, que obedezca instrucciones maliciosas, que produzca contenido dañino o que tome acciones no autorizadas. No es un atributo del modelo, sino del sistema: depende del contexto que se le entrega, de las herramientas que puede usar y de los filtros que rodean la salida.",
                        "La fiabilidad es la capacidad de mantener el servicio disponible y correcto. Exige monitorizar la inferencia, manejar errores, definir alternativas cuando el proveedor falla y garantizar que una respuesta no se pierde por el camino. En un LLM, la fiabilidad incluye además la consistencia semántica: que el sistema no contradiga la política de la empresa ni cambie de criterio entre dos peticiones equivalentes.",
                        "La escalabilidad es la capacidad de crecer sin degradar la experiencia. Se mide en latencia, throughput y coste por petición. Un sistema puede escalar en número de usuarios y volverse inservible si el tiempo hasta el primer token se dispara o si la factura crece más rápido que los ingresos. La robustez es la capacidad de seguir funcionando cuando cambian los datos, el modelo, el proveedor o el comportamiento de los usuarios. Un sistema robusto detecta la deriva y se adapta antes de que el usuario note el deterioro.",
                    ],
                },
                {
                    "h": "SLO, SLA y KPI",
                    "p": [
                        "Un objetivo de nivel de servicio, o SLO, es una meta interna y medible: por ejemplo, que el 99,5 % de las peticiones responda en menos de dos segundos o que el 97 % de las respuestas citation la fuente correcta. Un acuerdo de nivel de servicio, o SLA, es el contrato con el cliente que fija qué ocurre si no se cumple. Un indicador clave de desempeño, o KPI, conecta la operación con el negocio: retención, coste por resolución, tiempo ahorrado o ingresos por usuario.",
                        "La jerarquía importa. Los SLO son la herramienta del equipo para tomar decisiones técnicas; los SLA son compromisos externos que no conviene firmar sin margen; los KPI son el lenguaje con el que la dirección evalúa el valor. Un equipo que solo mide latencia y tokens puede cumplir sus SLO y fracasar en el KPI. Un equipo que solo persigue el KPI puede prometer un servicio que la infraestructura no sostiene.",
                        "La traducción entre niveles no es automática. Una reducción de latencia de 300 ms puede no mover la retención, mientras que una mejora del 2 % en la exactitud de las respuestas puede reducir las escalaciones humanas un 15 %. Hay que construir esa cadena con experimentos, no con intuiciones. Y hay que revisarla: los KPI cambian con el producto y los SLO con la arquitectura.",
                    ],
                },
                {
                    "h": "Del objetivo a la métrica operativa",
                    "p": [
                        "Cada objetivo necesita al menos una métrica directa y una de guardia. Para la fiabilidad, la disponibilidad y la tasa de errores; para la escalabilidad, la latencia p50 y p99, el throughput y el coste por mil peticiones; para la robustez, la tasa de respuestas fuera de política y la deriva de la distribución de entrada; para la seguridad, los intentos bloqueados, las filtraciones detectadas y los hallazgos de red teaming.",
                        "Las métricas deben tener dueño, umbral y acción. Un panel que nadie mira no es observabilidad, es decoración. Si la latencia p99 supera el umbral, ¿se escala, se degrada el modelo, se activa la caché o se avisa al equipo? Si la tasa de respuestas sin cita sube, ¿se bloquea el despliegue o se revisa el índice? Escribir la respuesta antes del incidente convierte una alerta en un procedimiento.",
                        "Por último, evita la métrica única. La exactitud promedio esconde los casos minoritarios; la latencia media esconde la cola; el coste total esconde el coste por usuario. Un tablero útil combina una métrica de negocio, una de calidad, una de latencia y una de seguridad, y las mira juntas. La conversación sobre por qué se movieron a la vez es donde aparece el aprendizaje operativo.",
                    ],
                },
            ],
            "brief": [
                "Seguridad, fiabilidad, escalabilidad y robustez son compromisos medibles, no eslóganes",
                "Los SLO guían al equipo, los SLA comprometen al negocio y los KPI conectan con el valor",
                "Cada objetivo necesita métricas directas, umbrales y una acción asociada",
                "Una sola métrica esconde los casos minoritarios, la cola y el coste real",
            ],
            "keys": [
                "Define SLO antes de firmar SLA; deja margen para la incertidumbre.",
                "Conecta cada métrica técnica con un KPI de negocio y revisa la cadena.",
                "Mide p99, no solo la media; la cola es donde vive la experiencia.",
                "Asigna dueño y acción a cada umbral del tablero.",
                "Combina calidad, latencia, coste y seguridad en la misma revisión.",
            ],
            "example": "Un equipo de soporte define un SLO de 1,8 segundos para el primer token y un KPI de resolución sin escalar. Al medir descubre que la latencia media es correcta, pero el p99 se dispara cuando el sistema recupera demasiados documentos. Ajustan el número de fragmentos y añaden una caché para las preguntas frecuentes. El p99 baja y la tasa de resolución sube, sin cambiar de modelo.",
            "caution": "Un SLA más exigente que el SLO interno es una promesa que se rompe sola. Si el equipo no puede sostener el objetivo en condiciones normales, tampoco lo hará en un pico.",
            "search": "objetivos seguridad fiabilidad escalabilidad robustez slo sla kpi latencia throughput disponibilidad métricas tablero",
        },
        {
            "id": "llmopsm2l3",
            "lnum": 3,
            "title": "Equipos, roles y madurez",
            "minutes": 11,
            "lead": "Nadie opera un LLM en solitario. Hacen falta perfiles que entiendan el modelo, los datos, el producto y la infraestructura, y una forma de medir cuánto ha avanzado la organización. La madurez no se compra: se construye con documentación, evaluación y hábitos operativos.",
            "diagram": ("matrix", {"rows": ["Nivel 0", "Nivel 1", "Nivel 2"], "cols": ["Documentación", "Evaluación", "Gobernanza"], "mark": 8}),
            "caption": "La madurez se lee por columnas: no basta documentar; hay que evaluar con datos y gobernar con procesos que se cumplan.",
            "sections": [
                {
                    "h": "Quién hace qué",
                    "p": [
                        "El ingeniero de datos construye y mantiene los pipelines que alimentan el sistema: recolección, limpieza, fragmentación, indexación y control de calidad. En LLMOps necesita además entender tokenización, deduplicación y filtrado de contenido sensible. El científico de datos o ingeniero de LLM investiga, ajusta y evalúa modelos; conoce arquitecturas, técnicas de adaptación y métricas. El ingeniero de IA construye el producto: integra la API, diseña la experiencia, escribe prompts y conecta herramientas.",
                        "El ingeniero de LLMOps es el dueño operativo del sistema. Su trabajo es que la aplicación siga siendo fiable, robusta, segura y escalable: define pipelines, monitoriza, optimiza latencia y coste, gestiona versiones y responde a incidentes. No necesariamente entrena el modelo, pero sí decide cómo se sirve, cómo se evalúa y cuándo un cambio puede llegar a producción. En organizaciones pequeñas, este rol se reparte entre varias personas; en las grandes, suele ser un equipo.",
                        "Alrededor de ese núcleo aparecen roles de plataforma, seguridad, red teaming, producto y cumplimiento. La seguridad revisa amenazas, permisos y fugas de datos; el red team intenta romper el sistema antes que un atacante; producto prioriza casos de uso y define el coste aceptable; cumplimiento traduce regulaciones en controles. La coordinación entre todos es parte del trabajo, no un extra.",
                    ],
                },
                {
                    "h": "Contratar o reconvertir",
                    "p": [
                        "Contratar un ingeniero de LLMOps desde fuera es difícil porque el campo es joven y los perfiles escasean. Las empresas suelen buscar personas con base de MLOps, infraestructura o desarrollo y formarles en las particularidades de los modelos generativos. Esa reconversión funciona cuando hay un plan: exponer al candidato a modelos reales, emparejarlo con ingenieros de LLM y darle responsabilidad sobre un servicio con métricas.",
                        "La formación útil no es un curso teórico aislado. Consiste en tocar el ciclo completo: procesar un corpus, construir un índice, evaluar un prompt, servir un modelo, medir latencia y responder a un incidente. Las habilidades de MLOps —versionado, automatización, nubes, contenedores— siguen siendo valiosas; lo que cambia es el objeto sobre el que se aplican y la velocidad a la que hay que iterar.",
                        "También conviene distinguir entre equipos que construyen infraestructura de LLMOps y equipos que construyen aplicaciones. Los primeros necesitan profundidad en sistemas distribuidos, GPU y plataformas; los segundos necesitan criterio de producto, evaluación y dominio. Mezclar ambos sin claridad produce equipos que compran herramientas sin saber qué problema resuelven o que reconstruyen lo que ya existía.",
                    ],
                },
                {
                    "h": "El modelo de madurez",
                    "p": [
                        "Una forma útil de medir la madurez es distinguir tres niveles. En el nivel 0 no hay prácticas de LLMOps: los modelos se prueban en notebooks, no hay evaluación sistemática, ni trazas, ni políticas. En el nivel 1 la organización aplica MLOps pero sin adaptarlo a los LLM: versiona modelos, tiene pipelines y monitoriza infraestructura, pero no mide calidad semántica ni gobierna el contenido.",
                        "En el nivel 2 hay prácticas específicas: documentación actualizada de decisiones, objetivos de negocio y riesgos; evaluación offline y online; trazas de cada respuesta con sus fuentes; controles de seguridad y privacidad; reversión probada; y un equipo con roles claros. No significa que no haya incidentes, sino que se detectan, se contienen y se aprenden.",
                        "La madurez se evalúa con preguntas concretas, no con impresiones. ¿Está documentada la elección del modelo y su coste frente a alternativas? ¿Se almacenan entradas y salidas con indexación? ¿Hay pruebas A/B periódicas? ¿Se monitorizan toxicidad y sesgo? ¿Existen procesos de cumplimiento y anonimización? ¿Se revisa la seguridad con regularidad? Un «no» no es una condena: es la siguiente mejora del plan.",
                    ],
                },
            ],
            "brief": [
                "Datos, modelo, producto, operación y seguridad son responsabilidades distintas que deben coordinarse",
                "El ingeniero de LLMOps es el dueño operativo del servicio, no solo de la infraestructura",
                "Reconvertir perfiles de MLOps funciona con práctica real y responsabilidad sobre métricas",
                "La madurez se mide por documentación, evaluación y gobernanza, no por herramientas compradas",
            ],
            "keys": [
                "Define quién responde a un incidente antes de que ocurra.",
                "Empareja perfiles: quien conoce el dominio con quien conoce la plataforma.",
                "Forma con un servicio real y métricas, no solo con materiales teóricos.",
                "Documenta decisiones, riesgos y costes; la memoria del equipo no escala.",
                "Usa el modelo de madurez como plan de mejora, no como etiqueta.",
            ],
            "example": "Una aseguradora crea un equipo de LLMOps con un ingeniero de datos, dos ingenieros de IA, un ingeniero de plataforma y un especialista de seguridad a tiempo parcial. Al principio todo el mundo toca todo y nadie es dueño de las alertas. Definen un tablero, un turno de guardia y un documento de decisiones. En tres meses reducen el tiempo medio de resolución de incidentes de seis horas a cuarenta minutos.",
            "caution": "Un equipo de diez personas sin roles claros no es más maduro que uno de tres con responsabilidades definidas. La madurez se nota en la claridad, no en el organigrama.",
            "search": "equipos roles ingeniero llmops datos ia científico plataforma seguridad madurez nivel documentación evaluación gobernanza contratar",
        },
    ],
    "quiz": {
        "id": "llmopsm2q",
        "title": "Cierre del módulo 02",
        "summary": [
            "LLMOps extiende MLOps a datos no estructurados, evaluación semántica y riesgo de contenido.",
            "El ciclo es continuo y obliga a versionar prompts, índices, herramientas y configuración.",
            "Seguridad, fiabilidad, escalabilidad y robustez se traducen en SLO, SLA y KPI con dueño y acción.",
            "La madurez se construye con documentación, evaluación y gobernanza, y se apoya en roles claros.",
        ],
        "questions": [
            {
                "q": "¿Cuál es una diferencia central entre MLOps y LLMOps?",
                "options": [
                    "LLMOps no necesita monitorización",
                    "La evaluación generativa no tiene una única respuesta correcta y exige métodos semánticos",
                    "MLOps solo funciona en la nube",
                    "LLMOps elimina la necesidad de datos",
                ],
                "answer": 1,
                "why": "En un generador no basta comparar con una etiqueta; hay que evaluar utilidad, fidelidad, formato y seguridad con conjuntos y criterios propios.",
            },
            {
                "q": "¿Qué relación hay entre SLO, SLA y KPI?",
                "options": [
                    "Son tres nombres para la misma métrica",
                    "El SLO es la meta interna, el SLA el compromiso externo y el KPI la conexión con el negocio",
                    "El KPI se firma con el cliente y el SLA se mide en el panel",
                    "El SLA siempre es más estricto que el SLO",
                ],
                "answer": 1,
                "why": "Cada nivel tiene un propósito y un público distinto; confundirlos lleva a prometer servicios que el equipo no puede sostener.",
            },
            {
                "q": "¿Qué debe incluir una métrica operativa para ser útil?",
                "options": [
                    "Solo un valor promedio",
                    "Dueño, umbral y una acción asociada",
                    "Un gráfico en tiempo real sin alertas",
                    "El nombre del proveedor del modelo",
                ],
                "answer": 1,
                "why": "Sin responsable, límite y respuesta prevista, la métrica se convierte en decoración y el incidente se descubre tarde.",
            },
            {
                "q": "¿Qué caracteriza el nivel 2 de madurez de LLMOps?",
                "options": [
                    "Usar el modelo más grande disponible",
                    "Tener documentación, evaluación, trazas, controles y reversión probada",
                    "No tener incidentes nunca",
                    "Haber comprado una plataforma comercial",
                ],
                "answer": 1,
                "why": "La madurez es un conjunto de prácticas verificables: documentar, medir, gobernar y responder, no una etiqueta de herramienta.",
            },
        ],
        "exercises": [
            "Escribe un SLO, un SLA y un KPI para una aplicación LLM de tu interés. Comprueba que cada uno tenga dueño, umbral y acción.",
            "Dibuja el organigrama mínimo de un equipo de LLMOps para un producto concreto e indica quién responde a una fuga de datos.",
            "Evalúa tu organización con las preguntas del modelo de madurez y elige las tres mejoras con mayor impacto para los próximos noventa días.",
        ],
        "search": "cierre módulo 02 llmops mlops marco operativo objetivos slo sla kpi equipos roles madurez gobernanza",
    },
}
