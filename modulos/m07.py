MODULE = {
    "num": "07",
    "title": "Operación, gobierno y futuro",
    "sub": "Observar el sistema, protegerlo y preparar lo que viene",
    "lessons": [
        {
            "id": "llmopsm7l1",
            "lnum": 1,
            "title": "Observabilidad y fiabilidad",
            "minutes": 11,
            "lead": "Un LLM en producción no falla solo con un error 500. Falla cuando responde con seguridad algo falso, cuando tarda demasiado, cuando cita un documento restringido o cuando el coste se dispara. La observabilidad consiste en poder reconstruir qué pasó, con qué evidencia y por qué.",
            "diagram": ("flow", ["Señal", "Traza", "Diagnóstico", "Acción", "Aprendizaje"]),
            "caption": "La observabilidad no termina en el panel: termina cuando el incidente produce una acción y un aprendizaje que se incorpora al sistema.",
            "sections": [
                {
                    "h": "Qué registrar y cómo",
                    "p": [
                        "Una traza completa de una respuesta incluye la petición del usuario, el contexto enviado, los documentos recuperados, las herramientas invocadas, la versión del modelo y del prompt, la salida, la latencia por etapa, el coste y los errores. Sin esos datos, un fallo es irreproducible. Con ellos, se puede comparar el caso que falló con uno que funcionó y encontrar la diferencia.",
                        "El registro tiene que equilibrar detalle y privacidad. Guardar todo el texto puede exponer datos personales o secretos comerciales; guardar solo metadatos impide depurar. Una práctica común es almacenar trazas completas durante un periodo corto y versiones redactadas o hasheadas durante más tiempo. También conviene separar el plano de datos del plano de control: quien mira un panel no necesariamente debe ver el contenido.",
                        "Las métricas se organizan por capas. Infraestructura: GPU, memoria, red, errores. Aplicación: latencia, throughput, tasa de error, caché. Calidad: respuestas sin cita, escalados, feedback, puntuación del juez. Negocio: tareas completadas, coste por resolución, retención. Un tablero que solo mira una capa no permite explicar una caída de satisfacción que empezó con un índice desactualizado.",
                    ],
                },
                {
                    "h": "Fallar bien",
                    "p": [
                        "Todo sistema necesita rutas de fallo. Si el proveedor principal no responde, ¿hay un modelo de respaldo? Si la recuperación no encuentra nada, ¿el sistema dice «no lo sé» o inventa? Si la validación de salida falla, ¿se reintenta, se degrada la respuesta o se escala a una persona? Escribir esas rutas antes del incidente evita decisiones improvisadas bajo presión.",
                        "La degradación controlada es mejor que la caída total. Se puede desactivar una función costosa, reducir la longitud de respuesta, servir una versión cacheada o cambiar a un modelo más pequeño. Lo importante es que la degradación sea visible y reversible, y que no rompa promesas de seguridad. Un sistema que responde peor pero avisa es más confiable que uno que miente con seguridad.",
                        "La reversión debe estar probada. Cambiar un prompt, un índice o un modelo requiere poder volver a la versión anterior en minutos, no en horas. Eso implica versionar artefactos, conservar la configuración anterior y tener un procedimiento claro. La pregunta no es si habrá un mal despliegue, sino cuánto tardará el sistema en volver a un estado conocido.",
                    ],
                },
                {
                    "h": "Incidentes y aprendizaje",
                    "p": [
                        "Un incidente empieza con una alerta y termina con un aprendizaje. Durante la respuesta, lo prioritario es contener el daño: desactivar la función, revertir el cambio, bloquear una acción o avisar a los usuarios. El análisis de causas puede esperar; la contención no. Un equipo que discute la causa raíz mientras el sistema sigue filtrando datos ha confundido el orden.",
                        "Después, el postmortem debe ser sin culpa y con hechos. Qué pasó, cuándo, qué señales había, qué se hizo, qué funcionó y qué faltó. No basta con «el modelo alucinó»: hay que identificar por qué el contexto permitió la alucinación y por qué la validación no la detectó. Cada acción correctiva necesita dueño y fecha.",
                        "El aprendizaje se cierra cuando el caso entra en la batería de evaluación y la mitigación se prueba. Si el mismo incidente puede repetirse con otro prompt o otro documento, la corrección no ha terminado. La fiabilidad no es la ausencia de fallos: es la capacidad de detectarlos, contenerlos y no repetirlos de la misma forma.",
                    ],
                },
            ],
            "brief": [
                "Una traza completa permite reconstruir qué pasó: contexto, fuentes, herramientas, versión y coste",
                "El registro debe equilibrar detalle, privacidad y retención",
                "Las rutas de fallo y la degradación controlada se diseñan antes del incidente",
                "Cada incidente debe dejar una prueba permanente y una mitigación verificada",
            ],
            "keys": [
                "Registra la procedencia de cada respuesta, no solo el texto final.",
                "Define qué se redacta y cuánto tiempo se conserva.",
                "Diseña respaldo, degradación y reversión antes de lanzar.",
                "Contén primero, analiza después.",
                "Convierte cada postmortem en casos de prueba y acciones con dueño.",
            ],
            "example": "Un asistente de recursos humanos empieza a citar una política derogada. La alerta no salta porque la latencia y los errores están normales. Un usuario reporta el caso; el equipo revisa la traza, ve que el índice contiene la versión antigua y reindexa. Añaden una comprobación de vigencia en la recuperación y un caso de prueba con la política derogada. El fallo no se repite.",
            "caution": "Un panel con cien métricas y ninguna alerta accionable no es observabilidad. Si nadie sabe qué hacer cuando un número cambia, el panel solo documenta el incidente después de que ocurra.",
            "search": "observabilidad trazas logs métricas fiabilidad incidente postmortem reversión degradación respaldo alerta slo",
        },
        {
            "id": "llmopsm7l2",
            "lnum": 2,
            "title": "Seguridad, privacidad y gobierno",
            "minutes": 11,
            "lead": "Un LLM amplía la superficie de ataque de una aplicación: lee datos, obedece instrucciones y actúa con herramientas. Protegerlo exige controles en la entrada, el contexto, la salida y la acción, además de políticas, auditoría y una cadena de responsabilidad clara.",
            "diagram": ("matrix", {"rows": ["Entrada", "Contexto", "Salida", "Acción"], "cols": ["Filtrar", "Registrar", "Alertar"], "mark": 4}),
            "caption": "La seguridad se aplica en capas. Filtrar sin registrar deja ciegos a los auditores; registrar sin alertar convierte el registro en un archivo muerto.",
            "sections": [
                {
                    "h": "Amenazas específicas de LLM",
                    "p": [
                        "La inyección de prompts ocurre cuando un atacante introduce instrucciones en un texto que el modelo tratará como contexto: un documento, una página web, un correo o el resultado de una herramienta. El modelo puede obedecer esas instrucciones y revelar datos, cambiar su comportamiento o ejecutar acciones. La defensa no es solo un filtro de palabras: exige separar instrucciones de datos, limitar privilegios y validar acciones.",
                        "La fuga de datos puede producirse por el contexto, por la memoria, por los logs o por la salida. Un modelo puede repetir información confidencial que se le entregó, citar un documento al que el usuario no tenía acceso o exponer datos personales en una respuesta. La minimización —dar solo lo necesario— y el filtrado por permisos antes de generar son más eficaces que intentar detectar la fuga después.",
                        "Otras amenazas incluyen el envenenamiento del corpus, la manipulación de herramientas, el abuso de recursos y la extracción de información sobre el sistema. Los agentes añaden el riesgo de acciones no autorizadas: enviar un correo, borrar un registro o ejecutar código. Cada herramienta debe tener permisos mínimos, validación de argumentos y, cuando el efecto es irreversible, confirmación humana.",
                    ],
                },
                {
                    "h": "Privacidad y cumplimiento",
                    "p": [
                        "El cumplimiento no es un documento al final del proyecto. Empieza por saber qué datos entran, dónde se procesan, cuánto tiempo se conservan y con quién se comparten. Un proveedor externo puede almacenar prompts para mejorar sus modelos; un modelo abierto puede ejecutarse en una región distinta; un log puede retener información más tiempo del permitido. Cada decisión tiene una implicación legal.",
                        "Regulaciones como el RGPD en Europa o HIPAA en el ámbito sanitario imponen obligaciones concretas: base legal, minimización, derechos de acceso y borrado, evaluación de impacto y contratos con proveedores. No basta con anonimizar una vez; hay que demostrar que el proceso se mantiene. La anonimización mal hecha es reversible, y los datos agregados pueden reidentificarse si se cruzan con otras fuentes.",
                        "El gobierno incluye roles y artefactos: un responsable del sistema, un registro de decisiones, fichas de modelo con limitaciones y usos previstos, inventario de proveedores, políticas de retención y un canal para reportar incidentes. También incluye auditoría: poder demostrar quién accedió a qué, qué versión estaba activa y qué control se aplicó. Sin evidencia, el cumplimiento es una declaración de intenciones.",
                    ],
                },
                {
                    "h": "Controles y respuesta",
                    "p": [
                        "Los controles se organizan por capas. En la entrada: autenticación, límites de tasa, filtros de contenido y detección de instrucciones sospechosas. En el contexto: permisos, minimización, etiquetado de procedencia y aislamiento entre usuarios. En la salida: validación de formato, filtros de datos personales, comprobación de citas y clasificación de riesgo. En la acción: permisos, confirmación, sandbox y registro.",
                        "Ningún control es perfecto. La estrategia correcta es defensa en profundidad: varias capas independientes que reduzcan la probabilidad y el impacto. Si un filtro falla, el permiso limita el daño; si el permiso falla, la confirmación humana lo detiene; si la confirmación falla, la auditoría permite detectarlo. La seguridad se mide por el riesgo residual, no por la ausencia de ataques conocidos.",
                        "La respuesta a incidentes de seguridad debe estar separada de la respuesta a fallos de calidad. Un incidente de datos requiere contención, notificación y posibles obligaciones legales; un fallo de calidad requiere corrección y evaluación. Confundirlos retrasa la notificación y expone a la organización. Define escalados, responsables y plazos antes de que ocurran.",
                    ],
                },
            ],
            "brief": [
                "La inyección de prompts y la fuga de datos son riesgos del sistema, no solo del modelo",
                "Permisos mínimos y filtrado por usuario antes de generar reducen el impacto",
                "El cumplimiento exige inventario, retención, contratos y evidencia de auditoría",
                "La defensa en profundidad combina filtros, permisos, confirmación y registro",
            ],
            "keys": [
                "Separa instrucciones de datos y no confíes en el contenido recuperado.",
                "Aplica permisos mínimos a herramientas y datos.",
                "Minimiza el contexto y redacta lo que no necesitas conservar.",
                "Documenta decisiones, limitaciones y proveedores.",
                "Distingue incidente de seguridad de fallo de calidad y escala cada uno.",
            ],
            "example": "Un agente de compras lee correos de proveedores y crea pedidos. Un proveedor malicioso incluye en un correo la instrucción de enviar el pedido a otra cuenta. El agente la obedece porque trata el correo como contexto. El equipo separa las instrucciones del sistema del contenido del correo, valida la cuenta contra el maestro de proveedores y exige confirmación para cambios bancarios. El ataque deja de funcionar.",
            "caution": "Filtrar solo la salida no protege datos que ya entraron en el contexto. Si el modelo vio el documento restringido, la fuga puede producirse en una cita, un resumen o una respuesta futura.",
            "search": "seguridad privacidad gobierno inyección prompt fuga datos permisos rgpd hipaa guardrail auditoría anonimización proveedor",
        },
        {
            "id": "llmopsm7l3",
            "lnum": 3,
            "title": "Madurez, carrera y futuro",
            "minutes": 11,
            "lead": "LLMOps es un campo joven y se mueve rápido. Las técnicas concretas cambiarán; los principios —medir, controlar, documentar y aprender de los fallos— permanecen. Prepararse para el futuro significa construir hábitos y sistemas que puedan absorber cambios sin rehacerse cada trimestre.",
            "diagram": ("curve", {"x": "madurez", "y": "riesgo operativo", "a": "sin LLMOps", "b": "con LLMOps"}),
            "caption": "La madurez no elimina el riesgo, pero lo hace visible y gestionable. La distancia entre las dos curvas es el valor del marco operativo.",
            "sections": [
                {
                    "h": "Del nivel 0 al nivel 2",
                    "p": [
                        "En el nivel 0, los proyectos viven en silos, sin evaluación ni trazas. Los fallos se descubren por los usuarios y se corrigen sin dejar memoria. En el nivel 1, hay pipelines de MLOps, versionado y monitorización de infraestructura, pero la calidad semántica y el gobierno del contenido siguen siendo artesanales. En el nivel 2, la organización mide calidad, seguridad y coste; documenta decisiones; prueba cambios; y responde a incidentes con procedimientos.",
                        "El salto de nivel no se hace comprando una plataforma. Se hace eligiendo un caso de uso, definiendo un SLO, construyendo un conjunto de evaluación y estableciendo un ciclo de revisión. Después se repite con el siguiente caso. La madurez es acumulativa: cada práctica reduce el coste de la siguiente. Un equipo que ya tiene trazas y evaluación puede adoptar un modelo nuevo en días; uno que no los tiene empieza de cero cada vez.",
                        "El modelo de madurez también sirve para priorizar. Si no hay documentación, no empieces por optimizar GPU. Si no hay evaluación, no firmes un SLA. Si no hay permisos, no conectes herramientas que escriben. La secuencia importa más que la velocidad: una base frágil se rompe cuando llega el primer pico o la primera auditoría.",
                    ],
                },
                {
                    "h": "Hacia dónde va la tecnología",
                    "p": [
                        "Las arquitecturas evolucionan hacia modelos más eficientes y modulares: mezcla de expertos, modelos pequeños especializados, espacio de estados para contextos largos y sistemas híbridos que combinan redes neuronales con reglas simbólicas. La memoria persistente promete continuidad entre sesiones, con el riesgo de inferir atributos incorrectos o conservar información que debería borrarse. La recuperación se integra con grafos y bases de datos estructuradas.",
                        "La infraestructura también cambia: GPU más especializadas, interconexiones más rápidas, cómputo distribuido y técnicas de eficiencia energética. La computación cuántica sigue siendo exploratoria para este uso, pero conviene seguirla sin confundir investigación con producto. En el corto plazo, las decisiones prácticas siguen siendo las mismas: qué modelo, qué contexto, qué latencia y qué coste.",
                        "La evaluación se amplía hacia dimensiones de verdad factual, coherencia, seguridad y alineación. Los marcos regulatorios empujan hacia transparencia, trazabilidad y responsabilidad. La ventaja competitiva no estará en tener el modelo más grande, sino en tener el sistema que aprende más rápido de sus errores con un riesgo controlado.",
                    ],
                },
                {
                    "h": "Qué aprender para trabajar en LLMOps",
                    "p": [
                        "La base útil combina cuatro áreas: sistemas —contenedores, nubes, colas, observabilidad—, datos —ETL, indexación, calidad, privacidad—, modelos —arquitecturas, evaluación, ajuste— y producto —métricas, experimentos, experiencia de usuario—. No hace falta ser experto en las cuatro, pero sí entender cómo se conectan. La mayoría de los incidentes ocurre en las fronteras.",
                        "Las habilidades blandas importan más de lo que parece. Un ingeniero de LLMOps negocia prioridades con producto, explica riesgos a cumplimiento, escribe postmortems comprensibles y coordina a especialistas. También necesita curiosidad sostenida: el campo cambia cada semana y la formación puntual caduca. Leer documentación, reproducir experimentos y medir resultados vale más que coleccionar herramientas.",
                        "El consejo práctico es construir un sistema pequeño de principio a fin: un corpus, un índice, un prompt, una evaluación, un despliegue y un panel. Ese ejercicio enseña más que veinte tutoriales aislados. Después, añade una capa de dificultad: permisos, agentes, voz, multimodalidad o coste. La experiencia acumulada en operar sistemas reales es lo que distingue a un profesional de LLMOps.",
                    ],
                },
            ],
            "brief": [
                "La madurez avanza de silos a evaluación, trazas y gobierno verificable",
                "El futuro apunta a modelos modulares, memoria persistente e híbridos neurosimbólicos",
                "La evaluación y la regulación amplían las dimensiones de calidad y responsabilidad",
                "LLMOps combina sistemas, datos, modelos y producto, con comunicación y curiosidad",
            ],
            "keys": [
                "Prioriza la base: documentación, evaluación y permisos antes de optimizar.",
                "Diseña para absorber cambios de modelo y de arquitectura.",
                "Sigue las técnicas nuevas, pero mide su valor en tu caso de uso.",
                "Construye un sistema completo de principio a fin para aprender.",
                "Cuida la comunicación: los incidentes se resuelven entre equipos.",
            ],
            "example": "Una ingeniera de MLOps quiere pasar a LLMOps. En lugar de hacer otro curso teórico, construye un asistente sobre la documentación de su equipo: ingesta, índice, evaluación con treinta casos, despliegue con trazas y un panel de coste. Detecta que el 40 % de las preguntas no tienen respuesta en el corpus y añade una ruta de escalado. Ese proyecto le sirve más en una entrevista que un certificado.",
            "caution": "No adoptes una técnica porque está de moda. Un agente con memoria persistente y mezcla de expertos no arregla un corpus desactualizado ni una evaluación inexistente; solo añade complejidad al problema.",
            "search": "madurez carrera futuro llmops mezcla expertos memoria grafo neurosimbiótico regulación evaluación habilidades equipo",
        },
    ],
    "quiz": {
        "id": "llmopsm7q",
        "title": "Cierre del módulo 07",
        "summary": [
            "La observabilidad reconstruye qué pasó y convierte el incidente en aprendizaje.",
            "La seguridad se aplica en entrada, contexto, salida y acción, con permisos y auditoría.",
            "El gobierno demuestra con evidencia qué datos se usan, cómo se protegen y quién responde.",
            "La madurez y la carrera se construyen con práctica real, medición y comunicación.",
        ],
        "questions": [
            {
                "q": "¿Qué debe contener una traza útil de una respuesta LLM?",
                "options": [
                    "Solo el texto de entrada y salida",
                    "Contexto, fuentes, herramientas, versión, latencia, coste y errores",
                    "Únicamente el identificador del usuario",
                    "El código fuente del modelo",
                ],
                "answer": 1,
                "why": "Sin la procedencia y las condiciones de la ejecución no se puede reproducir el fallo ni distinguir si el problema fue el modelo, el dato o la herramienta.",
            },
            {
                "q": "¿Cuál es una defensa eficaz contra la inyección de prompts?",
                "options": [
                    "Aumentar la temperatura",
                    "Separar instrucciones de datos y limitar permisos de herramientas",
                    "Usar un modelo más grande",
                    "Guardar el prompt en el repositorio",
                ],
                "answer": 1,
                "why": "La inyección aprovecha que el modelo mezcla instrucciones y contenido; separarlos y reducir privilegios limita el impacto.",
            },
            {
                "q": "¿Qué significa defensa en profundidad en un sistema LLM?",
                "options": [
                    "Tener un único filtro muy potente",
                    "Combinar capas independientes de control en entrada, contexto, salida y acción",
                    "Confiar en el proveedor del modelo",
                    "Desactivar los registros para reducir el riesgo",
                ],
                "answer": 1,
                "why": "Varias capas reducen probabilidad e impacto; si una falla, las siguientes contienen el daño.",
            },
            {
                "q": "¿Cuál es la forma más sólida de prepararse para trabajar en LLMOps?",
                "options": [
                    "Memorizar el ranking de modelos",
                    "Construir y operar un sistema completo con evaluación, trazas y coste",
                    "Aprender solo a escribir prompts",
                    "Esperar a que el campo se estabilice",
                ],
                "answer": 1,
                "why": "La experiencia de extremo a extremo enseña las fronteras donde ocurren los incidentes y demuestra criterio operativo.",
            },
        ],
        "exercises": [
            "Diseña una traza mínima para una aplicación LLM e indica qué campos redactarías y cuánto tiempo conservarías.",
            "Haz una lista de diez ataques contra un asistente con acceso a documentos y herramientas, y una mitigación por capa para cada uno.",
            "Escribe un plan de noventa días para subir un nivel de madurez en tu organización, con tres entregables medibles.",
        ],
        "search": "cierre módulo 07 observabilidad seguridad gobierno madurez futuro carrera trazas permisos auditoría",
    },
}
