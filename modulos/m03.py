MODULE = {
    "num": "03",
    "title": "Aplicaciones y casos de uso",
    "sub": "Recuperación, voz, recomendación y agentes: qué aporta cada patrón y qué exige operar",
    "lessons": [
        {
            "id": "llmopsm3l1",
            "lnum": 1,
            "title": "Conocimiento y recuperación",
            "minutes": 11,
            "lead": "Un modelo de lenguaje sabe mucho del mundo en general y nada de tu empresa. La generación aumentada por recuperación, o RAG, resuelve esa brecha buscando documentos relevantes antes de responder. Parece sencillo hasta que hay que decidir qué buscar, cómo fragmentarlo y cómo demostrar que la respuesta está respaldada.",
            "diagram": ("flow", ["Pregunta", "Recuperar", "Reordenar", "Generar", "Citar"]),
            "caption": "RAG no elimina la alucinación: la desplaza. Si la recuperación trae el fragmento equivocado, el modelo generará una respuesta equivocada con mucha seguridad.",
            "sections": [
                {
                    "h": "Por qué el modelo no sabe de tu empresa",
                    "p": [
                        "El conocimiento de un modelo está congelado en la fecha de corte de sus datos de entrenamiento y limitado a lo que esos datos contenían. No conoce el precio de tu catálogo de esta mañana, la política interna que cambió ayer ni el contrato firmado con un cliente concreto. Ajustarlo con esos datos es caro, lento y difícil de actualizar; además, el modelo puede mezclar información y perder trazabilidad.",
                        "RAG separa el conocimiento de la generación. El sistema guarda los documentos en un índice, busca los fragmentos relevantes para cada pregunta y los inserta en el contexto del modelo. La respuesta se construye sobre evidencia recuperada, no solo sobre memoria paramétrica. Esa separación permite actualizar el conocimiento sin reentrenar, limitar el acceso por permisos y citar la fuente exacta.",
                        "La arquitectura también tiene límites. El modelo solo puede usar lo que se le entrega; si el fragmento no está en el índice, no existe para él. Si el índice está desactualizado, la respuesta será coherente pero obsoleta. Y si la pregunta requiere agregar información de muchos documentos, recuperar tres fragmentos puede ser insuficiente. RAG no es una base de datos mágica: es un pipeline con decisiones de ingeniería.",
                    ],
                },
                {
                    "h": "El pipeline de recuperación",
                    "p": [
                        "El primer paso es la ingesta: convertir documentos de distintos formatos en texto limpio, eliminar duplicados, conservar metadatos y decidir qué partes son públicas, internas o restringidas. Después llega la fragmentación. Un fragmento demasiado grande diluye la señal y consume contexto; uno demasiado pequeño pierde la frase que da sentido. La estrategia habitual combina tamaño, solapamiento y estructura del documento, como títulos o secciones.",
                        "Cada fragmento se convierte en un vector mediante un modelo de embeddings y se almacena en un índice vectorial. Ante una pregunta, se calcula su vector y se buscan los vecinos más cercanos. La búsqueda semántica funciona bien cuando la pregunta y el documento usan palabras distintas para decir lo mismo, pero puede fallar con identificadores, códigos o nombres propios. Por eso muchos sistemas combinan búsqueda léxica y semántica, y añaden un reordenador que prioriza los resultados más útiles.",
                        "El contexto final no es «todos los documentos». Es una selección acotada, ordenada y etiquetada con su procedencia. El prompt debe indicar al modelo que responda solo con esa evidencia, que cite cuando corresponda y que reconozca cuándo no hay información suficiente. Sin esa instrucción, el modelo tiende a completar los huecos con conocimiento general, que es exactamente lo que RAG pretendía evitar.",
                    ],
                },
                {
                    "h": "Grounding, citas y límites",
                    "p": [
                        "Una respuesta está fundamentada cuando cada afirmación relevante puede rastrearse hasta una fuente recuperada. La cita no es un adorno: es el mecanismo que permite al usuario verificar y al equipo auditar. Un sistema que responde bien pero no puede decir de dónde salió la respuesta es difícil de corregir y peligroso en dominios regulados.",
                        "La evaluación de RAG tiene dos capas. La primera mide la recuperación: ¿aparece el documento correcto entre los primeros resultados? La segunda mide la generación: ¿la respuesta usa la evidencia, evita contradecirla y cita correctamente? Un sistema puede recuperar bien y generar mal, o recuperar mal y acertar por casualidad. Medir solo la respuesta final oculta cuál de las dos capas hay que arreglar.",
                        "Los límites aparecen cuando la pregunta exige razonamiento sobre muchas fuentes, cuando los documentos se contradicen o cuando el usuario no tiene permiso para ver el fragmento recuperado. En esos casos, la respuesta correcta puede ser «no lo sé» o «necesito más información». Diseñar ese comportamiento es parte del producto: un asistente que admite sus límites genera más confianza que uno que siempre responde.",
                    ],
                },
            ],
            "brief": [
                "RAG separa el conocimiento actualizable de la generación y permite citar fuentes",
                "La calidad depende de ingesta, fragmentación, búsqueda y reordenación, no solo del modelo",
                "El contexto debe ser acotado, ordenado y etiquetado con su procedencia",
                "Hay que evaluar recuperación y generación por separado, y permitir «no lo sé»",
            ],
            "keys": [
                "Empieza por la pregunta y el corpus, no por la base de datos vectorial.",
                "Diseña la fragmentación según la estructura real de los documentos.",
                "Combina búsqueda semántica y léxica cuando haya códigos o nombres propios.",
                "Obliga a citar y a reconocer la falta de evidencia.",
                "Mide recuperación y generación con conjuntos de prueba distintos.",
            ],
            "example": "Un bufete construye un asistente sobre su base de contratos. La primera versión usa fragmentos de mil tokens y recupera pasajes que mencionan cláusulas parecidas pero de otro cliente. El equipo añade metadatos de cliente y fecha, filtra por permisos antes de buscar, reduce el fragmento a la cláusula completa y obliga a citar el contrato y la página. Las respuestas útiles suben y las citas erróneas caen.",
            "caution": "Añadir más documentos al índice no mejora automáticamente la calidad. Un corpus ruidoso, duplicado o desactualizado hace que el recuperador compita consigo mismo y devuelva fragmentos peores.",
            "search": "rag recuperación conocimiento embeddings índice vectorial fragmentación chunking citas grounding búsqueda híbrida reordenación",
        },
        {
            "id": "llmopsm3l2",
            "lnum": 2,
            "title": "Lenguaje, voz y recomendación",
            "minutes": 11,
            "lead": "Los LLM no solo responden preguntas. Traducen, resumen, generan voz, alimentan recomendadores y personalizan experiencias. Cada modalidad añade una capa de ingeniería distinta y una forma distinta de fallar; operarlas bien exige medir la calidad en el canal donde el usuario las consume.",
            "diagram": ("loop", ["Texto", "Comprensión", "Generación", "Audio"]),
            "caption": "En voz, el bucle se cierra en segundos: transcribir, comprender, responder y sintetizar. La latencia de cada etapa se suma a la experiencia.",
            "sections": [
                {
                    "h": "Traducción y contenido multilingüe",
                    "p": [
                        "La traducción automática fue uno de los primeros usos a gran escala de los transformadores. Un LLM puede traducir con fluidez, adaptar el tono y mantener terminología específica si se le proporciona un glosario. La calidad depende menos del modelo que de la preparación: idioma de origen, dominio, estilo, nombres propios y restricciones de formato. Un texto legal y un tuit no se traducen con el mismo criterio.",
                        "El error típico es medir solo con métricas automáticas como BLEU, que comparan la salida con una referencia y penalizan paráfrasis válidas. Para un producto, importa más que el usuario entienda, que la marca se mantenga y que no se introduzcan ambigüedades legales. Una revisión humana por muestreo y una lista de errores críticos suelen ser más informativas que una puntuación agregada.",
                        "La operación multilingüe añade coste y complejidad: hay que detectar el idioma, elegir el modelo, gestionar la longitud (algunos idiomas ocupan más tokens), mantener glosarios y evaluar por separado. También hay que decidir qué se traduce y qué no: nombres de producto, códigos legales o expresiones culturales pueden requerir tratamiento especial.",
                    ],
                },
                {
                    "h": "Voz: del texto al audio y vuelta",
                    "p": [
                        "Un asistente de voz encadena al menos cuatro componentes: reconocimiento automático del habla, comprensión del texto, generación de la respuesta y síntesis de voz. Cada uno introduce latencia y errores. El reconocimiento puede confundir nombres o acentos; el modelo puede responder de forma demasiado larga para escucharla; la síntesis puede sonar artificial o pronunciar mal una marca.",
                        "La latencia percibida es crítica. En texto, el usuario tolera una espera de dos segundos; en voz, una pausa de un segundo ya parece un fallo de conexión. Los sistemas maduros usan respuestas parciales, streaming de audio y frases de relleno naturales. También diseñan para la interrupción: el usuario debe poder cortar al asistente sin que el sistema se quede atascado ni pierda el hilo.",
                        "La evaluación de voz no se limita a la transcripción. Hay que medir la tasa de palabras correctas, pero también la naturalidad, la prosodia, la adecuación del tono y la capacidad de recuperarse de un error. Un asistente que transcribe perfectamente pero responde con párrafos interminables es un mal asistente de voz aunque su modelo sea excelente.",
                    ],
                },
                {
                    "h": "Recomendación y personalización",
                    "p": [
                        "Los LLM pueden enriquecer un recomendador de dos maneras: como fuente de representaciones semánticas de productos y usuarios, y como generador de explicaciones o resúmenes personalizados. No sustituyen automáticamente a un sistema de filtrado colaborativo; añaden una capa de comprensión del contenido y del lenguaje que los modelos clásicos no tienen.",
                        "La personalización plantea un riesgo específico: inferir atributos que el usuario no ha declarado. Si el sistema deduce edad, género o situación familiar a partir de una conversación, puede acertar o equivocarse, pero en ambos casos crea una obligación de privacidad y explicabilidad. La personalización útil se basa en preferencias explícitas y en el contexto de la tarea, no en suposiciones sobre la identidad.",
                        "En producción, hay que medir el efecto en el usuario y no solo la relevancia offline. Un recomendador puede mejorar la métrica de clics y empeorar la satisfacción a largo plazo; una explicación generada puede sonar convincente y ser falsa. Los experimentos controlados, la diversidad de lo recomendado y la posibilidad de corregir o borrar preferencias son parte del diseño responsable.",
                    ],
                },
            ],
            "brief": [
                "Traducir bien exige glosario, dominio y revisión por muestreo, no solo una métrica automática",
                "La voz suma latencias y errores en cadena; hay que diseñar para interrupción y brevedad",
                "Los LLM enriquecen la recomendación con semántica y explicaciones, no sustituyen sin más al filtrado clásico",
                "La personalización debe basarse en preferencias explícitas y ser corregible",
            ],
            "keys": [
                "Adapta la evaluación al canal: texto, audio y recomendación fallan de formas distintas.",
                "Mide la latencia de cada etapa del pipeline de voz, no solo la total.",
                "Mantén glosarios y listas de errores críticos para traducción.",
                "No infieras atributos sensibles que el usuario no ha declarado.",
                "Prueba el efecto a largo plazo, no solo el clic inmediato.",
            ],
            "example": "Una cadena de hoteles lanza un asistente de voz para reservas. La transcripción es buena, pero las respuestas duran cuarenta segundos y el usuario cuelga. El equipo limita la respuesta a dos frases, añade streaming de audio y permite interrumpir. La tasa de reservas completadas sube sin cambiar el modelo de lenguaje, solo la experiencia de voz.",
            "caution": "Una voz sintética fluida puede ocultar que el sistema no ha entendido la petición. La naturalidad no es señal de corrección; hay que verificar la intención antes de responder con seguridad.",
            "search": "traducción multilingüe voz habla transcripción síntesis recomendación personalización multimodal latencia interrupción",
        },
        {
            "id": "llmopsm3l3",
            "lnum": 3,
            "title": "Agentes y sistemas agénticos",
            "minutes": 11,
            "lead": "Un agente no es un prompt más largo: es un sistema que interpreta un objetivo, decide pasos y actúa con herramientas. Esa autonomía abre casos de uso que un chatbot no alcanza y, al mismo tiempo, multiplica las formas de fallar. La pregunta operativa no es si se puede construir, sino si se puede controlar.",
            "diagram": ("flow", ["Objetivo", "Plan", "Herramienta", "Observación", "Respuesta"]),
            "caption": "El agente convierte el texto en acciones. Cada acción debe tener permisos, límites y una forma de comprobar su efecto.",
            "sections": [
                {
                    "h": "Del asistente al agente",
                    "p": [
                        "Un asistente responde a una petición con información. Un agente recibe un objetivo y decide cómo alcanzarlo: consulta una base de datos, envía un correo, crea un ticket o llama a otra API. La diferencia es el efecto sobre el mundo. Esa capacidad es valiosa cuando la tarea requiere varios pasos y la información cambia entre uno y otro, y es peligrosa cuando el efecto es irreversible o difícil de auditar.",
                        "Los sistemas agénticos suelen combinar un modelo de lenguaje con un conjunto de herramientas, una memoria de trabajo y un bucle de control. El modelo propone una acción; el sistema valida que la herramienta exista, que los argumentos sean correctos y que el usuario tenga permiso; la herramienta se ejecuta; el resultado vuelve al contexto; el ciclo continúa hasta cumplir el objetivo o agotar el presupuesto.",
                        "La calidad no depende solo del modelo. Depende del contrato de las herramientas, de la claridad del objetivo, de la capacidad de comprobar resultados y de los límites de seguridad. Un agente con herramientas mal documentadas inventará argumentos; uno sin criterio de parada repetirá pasos; uno sin permisos ejecutará acciones que no le corresponden.",
                    ],
                },
                {
                    "h": "Anatomía de un sistema agéntico",
                    "p": [
                        "La primera pieza es el objetivo observable. «Ayuda al cliente» no es un objetivo; «resuelve la incidencia o escala con un resumen» sí lo es. La segunda es el catálogo de herramientas, cada una con entradas, salidas, errores, permisos y efectos documentados. La tercera es la memoria: qué información se conserva entre pasos y qué se descarta para no llenar el contexto con ruido.",
                        "La cuarta pieza es el control. Un agente necesita un número máximo de pasos, un presupuesto de tiempo y coste, una lista de acciones prohibidas y una ruta de escalado a una persona. También necesita observabilidad: trazas de cada decisión, herramienta invocada, argumento, resultado y latencia. Sin trazas, un fallo es un misterio; con trazas, es un caso que se puede reproducir y corregir.",
                        "La quinta pieza es la evaluación. No basta con comprobar si la respuesta final es correcta; hay que evaluar la trayectoria: si eligió la herramienta adecuada, si respetó los permisos, si comprobó el efecto y si el coste fue razonable. Dos agentes pueden llegar al mismo resultado y uno haberlo hecho en tres pasos seguros mientras el otro encadena diez llamadas frágiles.",
                    ],
                },
                {
                    "h": "Cuándo y cómo desplegar agentes",
                    "p": [
                        "Un agente merece la pena cuando la tarea es abierta, la información está en fuentes diversas y el camino no puede fijarse de antemano. Si el proceso es estable y repetitivo, una automatización con reglas es más barata y predecible. Si el problema es una predicción acotada, un clasificador basta. La autonomía se reserva para el tramo donde hace falta juicio.",
                        "El despliegue debe ser gradual. Empieza en modo sugerencia: el agente propone acciones y un humano las aprueba. Después permite acciones reversibles con confirmación, luego acciones reversibles sin confirmación y, solo al final, acciones irreversibles con controles estrictos. Cada paso debe estar respaldado por evidencia de que la tasa de error y el coste son aceptables.",
                        "La operación incluye presupuestos, límites de pasos, sandbox para código, permisos por usuario, auditoría y una forma de detener el sistema. También incluye una política de datos: qué puede leer el agente, qué puede escribir y cuánto tiempo se conserva. Un agente sin política de datos es una brecha de seguridad esperando a ocurrir.",
                    ],
                },
            ],
            "brief": [
                "Un agente decide pasos y actúa; su riesgo principal es el efecto sobre el mundo",
                "Herramientas, memoria, control y trazas son tan importantes como el modelo",
                "Se evalúa la trayectoria, no solo la respuesta final",
                "La autonomía se despliega por niveles, empezando por sugerencia y acciones reversibles",
            ],
            "keys": [
                "Define el objetivo en términos observables y el criterio de parada antes del prompt.",
                "Documenta cada herramienta con permisos, errores y efectos.",
                "Clasifica acciones por riesgo y aplica controles proporcionales.",
                "Registra la trayectoria completa para poder reproducir fallos.",
                "Empieza con aprobación humana y amplía la autonomía solo con evidencia.",
            ],
            "example": "Un equipo de operaciones construye un agente que resuelve incidencias de pedidos. En la primera versión puede cancelar pedidos sin confirmación; un error de interpretación cancela el pedido equivocado. El equipo separa las acciones: consultar es libre, proponer una cancelación requiere aprobación y cancelar solo se permite dentro de una ventana y con verificación del importe. La autonomía se reduce, pero el sistema se vuelve desplegable.",
            "caution": "Un agente que funciona en una demo con veinte casos no demuestra que el proceso necesite un agente. Antes de construir, cuenta cuántos casos siguen un camino fijo y cuántos exigen juicio real.",
            "search": "agente agentes herramientas autonomía planificación trayectoria permisos sandbox escalado humano control presupuesto",
        },
    ],
    "quiz": {
        "id": "llmopsm3q",
        "title": "Cierre del módulo 03",
        "summary": [
            "RAG conecta el modelo con conocimiento actualizable y exige evaluar recuperación y generación por separado.",
            "Traducción, voz y recomendación añaden canales y latencias que cambian los criterios de calidad.",
            "Un agente decide pasos y actúa; su operación exige herramientas, permisos, trazas y presupuesto.",
            "La autonomía se despliega por niveles y se evalúa por la trayectoria, no solo por el resultado.",
        ],
        "questions": [
            {
                "q": "¿Qué problema resuelve principalmente RAG?",
                "options": [
                    "Que el modelo sea más grande",
                    "Conectar la generación con conocimiento actualizable y verificable",
                    "Eliminar por completo las alucinaciones",
                    "Reducir el tamaño del contexto a cero",
                ],
                "answer": 1,
                "why": "RAG recupera evidencia externa y la incorpora al contexto, lo que permite actualizar conocimiento y citar fuentes, aunque no garantiza la corrección.",
            },
            {
                "q": "¿Por qué la latencia es más crítica en un asistente de voz que en uno de texto?",
                "options": [
                    "Porque el audio ocupa más memoria",
                    "Porque las pausas se interpretan como fallos de conexión y rompen la conversación",
                    "Porque los modelos de voz son siempre más lentos",
                    "Porque la voz no se puede evaluar",
                ],
                "answer": 1,
                "why": "La conversación hablada exige respuestas rápidas y streaming; una pausa de un segundo ya deteriora la percepción de fluidez.",
            },
            {
                "q": "¿Qué debe incluir el contrato de una herramienta usada por un agente?",
                "options": [
                    "Solo el nombre y una descripción breve",
                    "Entradas, salidas, errores, permisos y efectos",
                    "El precio del modelo",
                    "La temperatura de generación",
                ],
                "answer": 1,
                "why": "El contrato define qué puede hacer la herramienta y con qué garantías; sin él, el agente inventa argumentos o ejecuta acciones no autorizadas.",
            },
            {
                "q": "¿Cómo se evalúa correctamente un agente?",
                "options": [
                    "Solo con la respuesta final",
                    "Con la trayectoria completa: pasos, herramientas, permisos, coste y resultado",
                    "Contando cuántos tokens genera",
                    "Comparando su prompt con el de otro agente",
                ],
                "answer": 1,
                "why": "Dos trayectorias pueden llegar al mismo resultado con riesgos y costes muy distintos; la evaluación debe mirar el camino, no solo el destino.",
            },
        ],
        "exercises": [
            "Diseña un pipeline RAG para un corpus de tu organización: ingesta, fragmentación, índice, recuperación y cita. Define una métrica para cada etapa.",
            "Elige una tarea de voz y descompón su latencia por etapa. Propón dos mejoras que no requieran cambiar el modelo.",
            "Escribe el contrato de tres herramientas para un agente y clasifica cada acción como lectura, escritura reversible o escritura irreversible.",
        ],
        "search": "cierre módulo 03 rag recuperación traducción voz recomendación agentes herramientas autonomía trayectoria",
    },
}
