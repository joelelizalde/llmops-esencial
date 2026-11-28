MODULE = {
    "num": "01",
    "title": "Del modelo a la producción",
    "sub": "Qué es un LLM, cómo está construido y qué criterios usar para elegir uno",
    "lessons": [
        {
            "id": "llmopsm1l1",
            "lnum": 1,
            "title": "Qué es un modelo de lenguaje",
            "minutes": 11,
            "lead": "Un modelo de lenguaje no es una base de datos ni un motor de reglas: es una función estadística que, dado un contexto, estima qué token viene después. Esa definición tan simple explica a la vez su utilidad y casi todos los problemas que aparecen cuando se pone en producción.",
            "diagram": ("flow", ["Texto", "Tokens", "Atención", "Predicción", "Respuesta"]),
            "caption": "El modelo no consulta una verdad almacenada: transforma el contexto en una distribución de probabilidad sobre el siguiente token.",
            "sections": [
                {
                    "h": "De la función al modelo generativo",
                    "p": [
                        "Un modelo de aprendizaje automático clásico aprende una función entre una entrada y una salida: dado un correo, decide si es spam; dada una imagen, estima si contiene un gato. Un modelo de lenguaje hace algo distinto. Recibe una secuencia de texto y devuelve una probabilidad para cada posible continuación. Al elegir una de esas continuaciones y repetir el proceso, genera párrafos, respuestas, código o traducciones.",
                        "Esa capacidad se apoya en tres conceptos que conviene separar. Un modelo fundacional es una arquitectura entrenada sobre grandes volúmenes de datos para adquirir representaciones generales del lenguaje. Un modelo de lenguaje grande es una implementación de ese modelo, ajustada para tareas lingüísticas. La inteligencia artificial generativa es la categoría más amplia: incluye modelos que producen texto, imágenes, audio o vídeo. En una conversación cotidiana los tres términos se mezclan, pero en operación importa saber qué pieza estás desplegando y qué esperas de ella.",
                        "El entrenamiento tiene dos fases habituales. En el preentrenamiento, el modelo aprende a predecir fragmentos ocultos de texto a partir de corpus enormes; no recibe etiquetas de negocio, solo regularidades estadísticas. Después, el ajuste fino o la alineación adaptan ese conocimiento general a instrucciones, formatos y preferencias. Ninguna de las dos fases garantiza que el modelo sepa distinguir lo verdadero de lo plausible; solo lo hace más útil para continuar texto de una manera determinada.",
                    ],
                },
                {
                    "h": "El transformador y la atención",
                    "p": [
                        "La arquitectura dominante desde 2017 es el transformador. Su innovación central es la autoatención: cada token calcula cuánto debe fijarse en los demás tokens de la secuencia para construir su representación. En la frase «el contrato no se firmó porque estaba incompleto», la atención permite que «incompleto» se relacione con «contrato» y no con «firmó», aunque haya varias palabras en medio. Esa capacidad de capturar dependencias largas sustituyó a las redes recurrentes, que procesaban el texto paso a paso.",
                        "La atención también permite procesar todos los tokens en paralelo durante el entrenamiento, lo que hizo posible escalar los modelos a miles de millones de parámetros. Para no perder el orden de la frase, se añade información posicional a cada token. El resultado es una arquitectura que puede mirar una ventana amplia de contexto, pero que no recuerda nada fuera de esa ventana ni entre llamadas distintas salvo que el sistema lo vuelva a enviar.",
                        "El coste de esa potencia es cuadrático en la longitud del contexto: duplicar el texto de entrada puede multiplicar por cuatro el trabajo de atención. Por eso la ventana de contexto es a la vez una promesa comercial y una restricción operativa. Los modelos modernos mitigan el problema con variantes de atención eficiente, caché de claves y valores o arquitecturas alternativas, pero ninguna elimina la necesidad de decidir qué información merece ocupar el contexto.",
                    ],
                },
                {
                    "h": "Qué significa operar un modelo probabilístico",
                    "p": [
                        "La salida de un modelo de lenguaje es una distribución, no un valor exacto. Dos ejecuciones con la misma entrada pueden producir respuestas distintas si la decodificación introduce muestreo aleatorio. Aunque se fije la temperatura a cero, el resultado depende de la versión del modelo, del tokenizador, de la longitud del contexto y del proveedor que sirve la inferencia. Esa variabilidad es manejable, pero exige tratar el modelo como un componente no determinista y probarlo en consecuencia.",
                        "El token es la unidad de trabajo. No coincide con la palabra ni con el carácter: un token puede ser un fragmento de palabra, un signo de puntuación o un espacio. Los costes, los límites de contexto y la latencia se miden en tokens, no en páginas. Un prompt que parece corto en pantalla puede consumir miles de tokens si incluye un documento extenso, y una respuesta aparentemente breve puede haberse generado con decenas de llamadas internas.",
                        "Operar un modelo implica, por tanto, medir tres cosas a la vez: la calidad de lo que produce, el coste de producirlo y el tiempo que tarda. Ninguna se puede optimizar de forma aislada. Un modelo más grande puede mejorar la calidad y arruinar el presupuesto; una respuesta más rápida puede ser más superficial; un contexto más amplio puede mejorar la precisión y disparar la factura. El trabajo de LLMOps consiste en mantener ese equilibrio con evidencia, no con intuiciones.",
                    ],
                },
            ],
            "brief": [
                "Un LLM estima la probabilidad del siguiente token; no consulta una verdad almacenada",
                "Modelo fundacional, LLM y IA generativa son capas distintas que conviene no confundir",
                "La autoatención captura dependencias largas, pero el contexto sigue siendo finito y caro",
                "La salida es probabilística y variable: hay que probarla como componente no determinista",
            ],
            "keys": [
                "Explica el modelo por lo que hace —predecir tokens— y no por lo que parece hacer.",
                "Distingue preentrenamiento, ajuste fino y alineación al hablar de capacidades.",
                "Trata la ventana de contexto como un presupuesto, no como un almacén gratuito.",
                "Mide calidad, latencia y coste en tokens desde el primer prototipo.",
                "Asume variabilidad entre ejecuciones y versiones; fija versiones y prueba cambios.",
            ],
            "example": "Un equipo construye un asistente interno de políticas de recursos humanos. En la demo responde con seguridad a todas las preguntas. En producción, un empleado pregunta por el permiso de paternidad en una comunidad autónoma concreta y el modelo inventa un número de días plausible. El equipo descubre que el corpus no contenía esa norma y que el modelo completó el hueco con una cifra verosímil. La corrección no fue cambiar de modelo, sino recuperar la cláusula exacta y obligar a citarla.",
            "caution": "Una puntuación alta en un benchmark público no demuestra que el modelo sirva para tu tarea. Los benchmarks miden capacidades generales con datos que el modelo pudo haber visto; tu dominio, tus formatos y tus errores tolerables son otra cosa.",
            "search": "modelo lenguaje fundacional generativo transformer atención token contexto preentrenamiento ajuste fino probabilidad inferencia",
        },
        {
            "id": "llmopsm1l2",
            "lnum": 2,
            "title": "Arquitecturas y familias",
            "minutes": 11,
            "lead": "No todos los modelos de lenguaje se usan igual. Un codificador bidireccional es excelente para clasificar y buscar; un decodificador autorregresivo es la base de los asistentes; un modelo secuencia a secuencia brilla traduciendo. Elegir la familia correcta ahorra dinero antes de escribir la primera línea de integración.",
            "diagram": ("stack", ["Encoder-only", "Decoder-only", "Encoder-decoder", "State space"]),
            "caption": "Cada familia impone una forma de entrada y salida. La arquitectura condiciona el coste, la latencia y los tipos de tarea que tienen sentido.",
            "sections": [
                {
                    "h": "Tres formas de leer y escribir",
                    "p": [
                        "Los modelos encoder-only, como la familia BERT, leen la secuencia completa en ambas direcciones y producen una representación de cada token o del conjunto. No generan texto libre; se usan para clasificar, extraer entidades, medir similitud y crear embeddings. Son más pequeños y baratos que un modelo generativo equivalente, y su salida es más fácil de evaluar porque el espacio de respuestas está acotado.",
                        "Los modelos decoder-only, como la familia GPT, leen el contexto y generan el siguiente token de forma autorregresiva. Son la arquitectura dominante en asistentes, generación de código y aplicaciones conversacionales. Su fortaleza es la flexibilidad: con el mismo modelo se puede resumir, extraer, traducir o razonar si se le da el formato adecuado. Su debilidad es que cada token generado requiere una pasada por la red, lo que hace que la latencia crezca con la longitud de la respuesta.",
                        "Los modelos encoder-decoder, como T5 o BART, separan la comprensión de la generación: un codificador construye una representación de la entrada y un decodificador produce la salida condicionada por ella. Encajan bien en traducción, resumen y transformaciones de formato donde la entrada y la salida son secuencias distintas. En la práctica, muchos equipos usan un decoder-only para casi todo porque simplifica la plataforma, aunque un encoder-decoder especializado pueda ser más eficiente en su nicho.",
                    ],
                },
                {
                    "h": "Más allá del transformador",
                    "p": [
                        "La familia de modelos de espacio de estados, representada por arquitecturas como Mamba, propone procesar secuencias con un coste lineal en lugar de cuadrático. En lugar de comparar todos los tokens entre sí, mantienen un estado que se actualiza a medida que avanza la secuencia. Esto resulta atractivo para contextos muy largos, audio o series temporales, donde la atención completa se vuelve prohibitiva. Su adopción en producción aún es menor y su ecosistema de herramientas es más joven.",
                        "Los modelos de mezcla de expertos introducen otro tipo de eficiencia. En lugar de activar todos los parámetros para cada token, un mecanismo de enrutamiento selecciona unos pocos expertos. El modelo puede tener una capacidad total enorme y un coste de cómputo por token mucho menor. El precio es la complejidad: el enrutamiento puede desequilibrarse, el entrenamiento es más delicado y la memoria necesaria para alojar todos los expertos sigue siendo alta.",
                        "También existen modelos multimodales que aceptan texto, imagen, audio o vídeo en la misma entrada. Para el equipo de operaciones, la consecuencia práctica es que el pipeline de datos deja de ser solo texto: aparecen imágenes que hay que redimensionar, audio que hay que transcribir y vídeos que hay que muestrear. La evaluación se complica porque el error puede estar en la modalidad de entrada, en la fusión o en la generación.",
                    ],
                },
                {
                    "h": "Modelos pequeños y especializados",
                    "p": [
                        "Durante un tiempo la carrera fue hacer modelos cada vez más grandes. Hoy convive con la carrera contraria: modelos pequeños que resuelven una tarea concreta con menos latencia, menos coste y más control. Un modelo de tres o siete mil millones de parámetros, ajustado para clasificar incidencias o extraer campos de una factura, puede superar a un modelo frontera en esa tarea y ser diez veces más barato.",
                        "La clave está en no confundir capacidad general con rendimiento en la tarea. Un modelo pequeño no sabe improvisar sobre temas que no ha visto, pero tampoco necesita hacerlo si el problema está bien acotado y existe un conjunto de evaluación representativo. La especialización permite además desplegar en local, cumplir requisitos de residencia de datos y reducir la dependencia de un proveedor externo.",
                        "La decisión entre una familia y otra no es ideológica. Empieza por enumerar las operaciones reales del producto: ¿clasificar, buscar, extraer, resumir, conversar, ejecutar herramientas? Después mide con datos propios qué arquitectura cumple el umbral de calidad al menor coste total. Muchas plataformas terminan usando varias: un encoder para recuperar, un decoder pequeño para redactar y un modelo mayor solo para los casos que lo justifican.",
                    ],
                },
            ],
            "brief": [
                "Encoder-only clasifica y representa; decoder-only genera; encoder-decoder transforma secuencias",
                "Los modelos de espacio de estados reducen el coste en contextos muy largos",
                "La mezcla de expertos aumenta capacidad sin activar todos los parámetros",
                "Un modelo pequeño especializado suele ganar en coste y control dentro de su nicho",
            ],
            "keys": [
                "Elige la arquitectura por la forma de la tarea, no por el tamaño del modelo.",
                "No uses un generador para una clasificación que un encoder resuelve mejor.",
                "Considera modelos pequeños cuando el dominio y la evaluación están acotados.",
                "Conoce el coste real de la arquitectura: atención cuadrática, expertos y multimodalidad.",
                "Diseña la plataforma para alojar varias familias, no para depender de una sola.",
            ],
            "example": "Una empresa de logística necesita extraer número de pedido, fecha y dirección de correos de clientes. El primer prototipo usa un modelo generativo grande y acierta el 93 %, pero cuesta y tarda demasiado. El equipo entrena un encoder pequeño para clasificar la intención y un extractor ligero para los campos, y reserva el modelo grande para los correos ambiguos. La precisión sube al 96 % y el coste por correo cae un 70 %.",
            "caution": "Un modelo especializado no es automáticamente más barato: hay que contar el entrenamiento, la evaluación, el mantenimiento y el coste de oportunidad. Si el volumen es bajo, una API generalista puede seguir siendo la opción más sensata.",
            "search": "arquitectura encoder decoder secuencia secuencia bert gpt t5 espacio estados mamba mezcla expertos modelo pequeño especializado multimodal",
        },
        {
            "id": "llmopsm1l3",
            "lnum": 3,
            "title": "Elegir modelo sin enamorarse",
            "minutes": 11,
            "lead": "La elección de modelo no se decide en una tabla de benchmarks, sino en la intersección de calidad, coste, latencia, privacidad y riesgo contractual. Un modelo que gana por poco en una prueba pública puede perder por mucho cuando se calcula la factura completa o cuando hay que explicar dónde se procesan los datos.",
            "diagram": ("bars", [("Abierto", 0.72), ("Propietario", 0.86)]),
            "caption": "Los modelos propietarios suelen partir con ventaja en calidad bruta; los abiertos recuperan terreno en control, coste marginal y residencia de datos.",
            "sections": [
                {
                    "h": "La comparativa que importa",
                    "p": [
                        "Antes de mirar modelos, escribe los requisitos. ¿Qué tareas debe resolver? ¿Qué calidad mínima es aceptable? ¿Cuánto puede tardar la primera respuesta? ¿Cuánto cuesta cada operación? ¿Dónde pueden residir los datos? ¿Qué licencia permite el uso comercial? ¿Qué pasa si el proveedor cambia el modelo o sube el precio? Estas preguntas convierten una elección infinita en un conjunto pequeño de candidatos.",
                        "La calidad se mide con un conjunto propio de casos representativos, no con una demo de diez ejemplos. Incluye casos fáciles, casos límite, entradas adversas y ejemplos donde el modelo anterior fallaba. Compara las salidas a ciegas y anota no solo si la respuesta es correcta, sino si es útil, si respeta el formato y si cita la fuente. Un modelo puede acertar la respuesta y suspender la tarea por no seguir el contrato de salida.",
                        "El coste total incluye tokens de entrada, tokens de salida, llamadas de herramientas, reintentos, almacenamiento, evaluación y personas que revisan. La latencia incluye la cola, la red y el tiempo hasta el primer token, no solo el tiempo total. Y el riesgo incluye la dependencia de una versión que puede desaparecer, los límites de uso y las condiciones de tratamiento de datos. La decisión correcta suele ser un compromiso explícito entre estas dimensiones.",
                    ],
                },
                {
                    "h": "Abierto frente a propietario",
                    "p": [
                        "Un modelo propietario se consume como servicio: se paga por uso, se obtiene acceso inmediato a capacidades de frontera y el proveedor se encarga de la infraestructura. Es la opción más rápida para validar un producto y suele ofrecer la mejor calidad bruta. A cambio, el control es limitado: no puedes inspeccionar los pesos, dependes de la disponibilidad del proveedor y los datos salen de tu perímetro salvo que exista una modalidad privada.",
                        "Un modelo abierto permite descargar los pesos y ejecutarlo donde decidas. Eso facilita la residencia de datos, la personalización y la previsión de costes a largo plazo, pero traslada a tu equipo la carga de servir, escalar, parchear y evaluar. El coste marginal puede ser muy bajo con volumen alto y muy alto con volumen bajo, porque la GPU se paga aunque no haya tráfico. Además, «abierto» no siempre significa lo mismo: conviene leer la licencia y las restricciones de uso comercial.",
                        "La respuesta rara vez es exclusiva. Muchas plataformas usan una API gestionada para el camino principal y un modelo abierto como respaldo o para tareas sensibles. Otras enrutan por dificultad: un modelo pequeño para el 80 % de las peticiones y uno mayor para el 20 % restante. Esa arquitectura híbrida reduce coste y mantiene calidad, a cambio de más complejidad operativa y de una evaluación que debe cubrir ambos caminos.",
                    ],
                },
                {
                    "h": "Del benchmark a la decisión",
                    "p": [
                        "Los benchmarks públicos son útiles para descartar candidatos, no para elegirlos. Miden tareas estandarizadas, a menudo en inglés, con métricas que no coinciden con la experiencia del usuario. Un modelo que lidera una tabla de razonamiento matemático puede ser mediocre redactando correos en español con el tono de la marca. Úsalos como filtro de entrada y reserva la decisión para tu propia evaluación.",
                        "La evaluación debe ser reproducible. Fija la versión del modelo, la temperatura, el prompt del sistema y el conjunto de casos. Guarda las salidas y las puntuaciones. Cuando el proveedor actualice el modelo, vuelve a ejecutar la misma batería y compara. Sin esa línea base, cualquier cambio parece una mejora y cualquier regresión se descubre tarde, en producción y a costa de los usuarios.",
                        "Por último, decide cómo vas a cambiar de modelo. Un adaptador de proveedor, un contrato de salida estable y una batería de pruebas común permiten sustituir el motor sin reescribir la aplicación. La portabilidad no es un lujo arquitectónico: es la garantía de que la decisión de hoy no se convierte en una trampa dentro de seis meses.",
                    ],
                },
            ],
            "brief": [
                "Los requisitos de tarea, coste, latencia, privacidad y licencia acotan los candidatos",
                "La calidad se mide con casos propios, a ciegas y con el contrato de salida incluido",
                "Propietario acelera; abierto da control; la arquitectura híbrida suele ganar",
                "Los benchmarks filtran, pero no sustituyen a la evaluación en tu dominio",
            ],
            "keys": [
                "Escribe los criterios de decisión antes de mirar el catálogo de modelos.",
                "Incluye en la comparación los reintentos, la supervisión y el coste de cambiar.",
                "Lee la licencia y las condiciones de datos; no las des por supuestas.",
                "Fija versiones y conserva una batería de evaluación reproducible.",
                "Diseña una capa de abstracción para poder sustituir el modelo.",
            ],
            "example": "Una startup de atención al cliente compara tres modelos. El más caro gana en una prueba pública, pero al medirlo con 300 conversaciones reales empata con un modelo abierto en calidad y triplica el coste por resolución. Eligen el abierto para el flujo estándar y mantienen el propietario para casos complejos. La decisión no se basó en el ranking, sino en el coste por conversación resuelta y en la posibilidad de ejecutar el modelo en su propia nube.",
            "caution": "Cambiar de modelo no es cambiar una cadena de texto. Los prompts, los formatos de salida, las herramientas y los umbrales de evaluación están calibrados para un modelo concreto; al sustituirlo hay que recalibrar todo el sistema.",
            "search": "elegir modelo benchmark abierto propietario licencia coste latencia privacidad evaluación portabilidad build buy",
        },
    ],
    "quiz": {
        "id": "llmopsm1q",
        "title": "Cierre del módulo 01",
        "summary": [
            "Un LLM predice el siguiente token a partir del contexto; su comportamiento es probabilístico y variable.",
            "El transformador y la autoatención explican la capacidad de contexto, pero también su coste cuadrático.",
            "Encoder, decoder, encoder-decoder y espacio de estados responden a formas distintas de tarea.",
            "Elegir modelo es un compromiso medido entre calidad, coste, latencia, privacidad y licencia.",
        ],
        "questions": [
            {
                "q": "¿Qué hace exactamente un modelo de lenguaje al generar texto?",
                "options": [
                    "Buscar la respuesta en una base de datos interna",
                    "Estimar la probabilidad del siguiente token y repetir el proceso",
                    "Aplicar reglas gramaticales escritas por sus creadores",
                    "Consultar una copia de internet en tiempo real",
                ],
                "answer": 1,
                "why": "El modelo produce una distribución sobre el siguiente token; la generación es la repetición de esa predicción condicionada por el contexto.",
            },
            {
                "q": "¿Qué familia usarías para obtener embeddings y clasificar textos con buen coste?",
                "options": [
                    "Un decoder-only de frontera",
                    "Un encoder-only",
                    "Un modelo de mezcla de expertos",
                    "Un modelo de difusión",
                ],
                "answer": 1,
                "why": "Los encoder-only leen la secuencia completa y producen representaciones útiles para clasificación, búsqueda y similitud, con menos coste que un generador.",
            },
            {
                "q": "¿Cuál es el principal riesgo de elegir un modelo solo por su posición en un benchmark público?",
                "options": [
                    "Que el benchmark sea demasiado difícil",
                    "Que no refleje tu dominio, tu formato ni tus errores tolerables",
                    "Que el modelo sea siempre más lento",
                    "Que no tenga ventana de contexto",
                ],
                "answer": 1,
                "why": "Los benchmarks miden tareas estandarizadas; la calidad relevante depende de tus casos, tu contrato de salida y tu coste por tarea.",
            },
            {
                "q": "¿Qué ventaja operativa ofrece un modelo abierto frente a uno propietario?",
                "options": [
                    "Siempre tiene más parámetros",
                    "Permite controlar dónde se ejecuta y cómo se protegen los datos",
                    "No necesita evaluación",
                    "Elimina la latencia de red",
                ],
                "answer": 1,
                "why": "Al ejecutar los pesos en tu infraestructura puedes controlar residencia, personalización y coste, aunque asumes la carga de servir y mantener el modelo.",
            },
        ],
        "exercises": [
            "Elige una tarea de tu organización y escribe los cinco requisitos que debe cumplir un modelo para resolverla. Convierte cada requisito en una prueba medible.",
            "Compara un modelo abierto y uno propietario para esa tarea con al menos veinte casos reales. Anota calidad, latencia, coste por caso y condiciones de datos.",
            "Diseña una capa de abstracción mínima que permita cambiar de proveedor sin tocar la lógica de negocio. Enumera qué partes del prompt y del formato habría que recalibrar.",
        ],
        "search": "cierre módulo 01 modelo lenguaje transformer arquitectura encoder decoder elección benchmark coste latencia licencia",
    },
}
