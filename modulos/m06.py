MODULE = {
    "num": "06",
    "title": "Inferencia y plataforma",
    "sub": "Latencia, serving, capacidad y coste real de poner un modelo a escala",
    "lessons": [
        {
            "id": "llmopsm6l1",
            "lnum": 1,
            "title": "Latencia y rendimiento",
            "minutes": 11,
            "lead": "En un LLM, la latencia no es un número: es una curva. El tiempo hasta el primer token, el ritmo de generación y la cola del percentil 99 determinan si la experiencia se siente instantánea o rota. Optimizar solo la media es la forma más rápida de engañarse.",
            "diagram": ("latency", {"x": "tráfico", "y": "latencia"}),
            "caption": "El p50 puede parecer estable mientras el p99 se dispara con la carga. La experiencia del usuario vive en la cola, no en la media.",
            "sections": [
                {
                    "h": "Descomponer el tiempo",
                    "p": [
                        "Una petición a un LLM atraviesa varias etapas: autenticación, construcción del contexto, recuperación, cola en el proveedor, prefill del prompt, generación de tokens y postprocesado. Cada una aporta latencia y algunas crecen con la longitud. El tiempo hasta el primer token mide la espera inicial; el tiempo por token de salida mide la fluidez; el total mide la duración completa. Los tres importan y no se optimizan igual.",
                        "El prefill procesa el prompt y es más costoso cuanto más largo es el contexto. La generación produce tokens uno a uno y depende del tamaño del modelo y del hardware. La recuperación añade una búsqueda y, si hay reordenación, otra pasada. La red añade ida y vuelta. Sin descomponer el tiempo, es fácil culpar al modelo cuando el cuello de botella está en el índice o en una herramienta lenta.",
                        "El streaming mejora la latencia percibida aunque no reduzca el tiempo total: el usuario ve texto antes y tolera mejor la espera. Pero también expone errores a mitad de respuesta y complica la validación. Si el sistema debe comprobar la salida antes de mostrarla, el streaming y la seguridad compiten. La solución habitual es transmitir texto y validar por capas, aceptando que algunas respuestas se corrijan o se corten.",
                    ],
                },
                {
                    "h": "Rendimiento y concurrencia",
                    "p": [
                        "El throughput mide cuántas peticiones o tokens por segundo puede atender el sistema. No es lo mismo que latencia: un sistema puede procesar muchos tokens por segundo en total y tardar demasiado en cada petición individual. El batching agrupa peticiones para aprovechar la GPU, mejora el throughput y puede aumentar la latencia de cada petición. El equilibrio depende del producto.",
                        "La concurrencia introduce colas. Con carga baja, la latencia es la del modelo; con carga alta, la latencia incluye la espera. Los sistemas maduros usan límites de concurrencia, priorización y degradación controlada. Por ejemplo, reservar capacidad para peticiones interactivas y enviar trabajos por lotes a una cola separada. Sin esa separación, un proceso masivo puede arruinar la experiencia de todos.",
                        "La longitud del contexto y de la respuesta afecta a todo. Un prompt que crece con el historial consume más prefill y más memoria; una respuesta larga multiplica los tokens generados. Medir la latencia sin segmentar por longitud produce promedios engañosos. Segmenta por tipo de petición, longitud de entrada y longitud de salida, y compara siempre en condiciones equivalentes.",
                    ],
                },
                {
                    "h": "Caché y optimización",
                    "p": [
                        "La caché de respuestas evita repetir el mismo trabajo para preguntas idénticas o casi idénticas. Funciona bien en preguntas frecuentes, políticas estables o catálogos que cambian poco. Su riesgo es servir una respuesta obsoleta o personalizada a la persona equivocada. La clave de caché debe incluir el contexto relevante y respetar los permisos; una caché global sin segmentación es una fuga esperando.",
                        "La caché de prefijos reutiliza el procesamiento de un prompt largo que se repite, como un manual de instrucciones o un documento de referencia. Muchos proveedores la ofrecen de forma automática y reducen el coste y la latencia del prefill. Para aprovecharla, conviene colocar la parte estable del contexto al principio y la variable al final. Es un detalle de diseño con impacto directo en la factura.",
                        "Otras técnicas incluyen reducir el número de tokens, resumir el historial, usar modelos más pequeños para tareas simples y limitar la longitud de salida. Ninguna es gratuita: reducir contexto puede perder precisión; limitar la salida puede truncar información. La optimización debe guiarse por una métrica de calidad y otra de coste, no por la intuición de que menos tokens siempre es mejor.",
                    ],
                },
            ],
            "brief": [
                "Latencia total, tiempo al primer token y tiempo por token miden experiencias distintas",
                "El throughput y la latencia compiten; el batching mejora uno y puede empeorar el otro",
                "La cola p99 es donde se rompe la experiencia, no la media",
                "La caché ahorra coste y tiempo, pero exige claves correctas y control de obsolescencia",
            ],
            "keys": [
                "Descompón la latencia por etapa antes de optimizar.",
                "Mide p50 y p99 segmentados por longitud y tipo de petición.",
                "Separa tráfico interactivo de trabajos por lotes.",
                "Diseña la caché con permisos y invalidación desde el principio.",
                "Coloca el contexto estable al inicio para aprovechar la caché de prefijos.",
            ],
            "example": "Un asistente jurídico tarda 1,2 segundos de media, pero los usuarios se quejan. Al medir por percentiles descubren que el p99 supera los nueve segundos cuando el documento es largo. Añaden streaming, limitan el contexto a las cláusulas relevantes y mueven la reordenación a un servicio aparte. La media baja poco, pero la percepción mejora porque el primer token llega antes.",
            "caution": "Optimizar la latencia media puede empeorar la experiencia si se recorta la calidad o se ignoran los casos lentos. Un sistema rápido que responde mal no es un sistema rápido.",
            "search": "latencia tiempo primer token throughput p50 p99 batching concurrencia streaming caché prefijos contexto rendimiento",
        },
        {
            "id": "llmopsm6l2",
            "lnum": 2,
            "title": "Servir modelos",
            "minutes": 11,
            "lead": "Servir un LLM es elegir dónde vive el cómputo y cómo se reparte entre peticiones. Una API gestionada minimiza la operación; una GPU propia maximiza el control. Entre ambos hay un espectro de arquitecturas que conviene elegir por volumen, latencia y requisitos de datos, no por preferencia tecnológica.",
            "diagram": ("stack", ["API gestionada", "GPU dedicada", "Clúster", "Autoescalado"]),
            "caption": "La plataforma crece en capas: del servicio externo al clúster con autoescalado. Cada capa añade control y también responsabilidad operativa.",
            "sections": [
                {
                    "h": "API gestionada frente a autohospedaje",
                    "p": [
                        "Una API gestionada ofrece el modelo como servicio: se paga por token, se obtiene disponibilidad y escalado sin gestionar GPU y se accede a versiones nuevas con relativa rapidez. Es la opción natural para validar, para volúmenes bajos o para equipos sin experiencia en infraestructura. Sus límites son el coste a gran escala, la latencia de red, la dependencia del proveedor y las condiciones de tratamiento de datos.",
                        "El autohospedaje ejecuta los pesos en tu infraestructura. Permite controlar la versión, la residencia, la personalización y el coste marginal cuando la utilización es alta. Exige GPU, planificación de capacidad, contenedores, monitorización y guardias. También exige aceptar que el rendimiento depende de la calidad de la implementación: dos equipos con el mismo modelo pueden obtener latencias muy distintas según el servidor, el batching y la cuantización.",
                        "La decisión no es binaria. Un patrón común es usar una API para el tráfico variable y un modelo propio para tareas sensibles o de alto volumen. Otro es usar un proveedor como respaldo cuando la capacidad propia se agota. La arquitectura debe permitir cambiar de ruta sin reescribir la aplicación; para eso sirven una capa de abstracción y un contrato de salida común.",
                    ],
                },
                {
                    "h": "Acelerar la inferencia",
                    "p": [
                        "La cuantización reduce la precisión de los pesos, por ejemplo de 16 a 8 o 4 bits, para disminuir memoria y aumentar velocidad. Puede degradar la calidad, especialmente en tareas de razonamiento o en idiomas con pocos datos. La clave es medir la degradación en tu conjunto de evaluación y no asumir que el modelo cuantizado se comporta igual que el original.",
                        "La destilación entrena un modelo pequeño para imitar a uno grande. Permite reducir latencia y coste manteniendo parte de la calidad, a cambio de un proceso de entrenamiento y de datos representativos. Es útil cuando la tarea está bien definida y el modelo grande se usa como profesor. No sustituye a la evaluación: un destilado puede fallar en los casos límite que el profesor resolvía.",
                        "Los servidores de inferencia modernos implementan batching continuo, paginación de memoria, caché de claves y valores y paralelismo. Herramientas como vLLM o TGI han popularizado estas técnicas en modelos abiertos. La ganancia depende del hardware y del patrón de tráfico. Un servidor optimizado para throughput puede no serlo para latencia interactiva; elige la configuración según la métrica que gobierna tu producto.",
                    ],
                },
                {
                    "h": "Despliegue y operación",
                    "p": [
                        "El despliegue de un modelo propio sigue patrones conocidos: contenedor inmutable, configuración externalizada, comprobaciones de salud, límites de recursos y registro de versiones. Añade particularidades: la GPU no se comparte como una CPU, el arranque es lento y la memoria es finita. Un pod que se reinicia puede tardar minutos en estar listo; el autoescalado debe tenerlo en cuenta.",
                        "El autoescalado basado en CPU suele ser insuficiente. Mejor escalar por profundidad de cola, tokens por segundo o latencia objetivo. También conviene enfriar y calentar réplicas con cuidado: apagar una GPU ahorra dinero, pero volver a arrancarla puede tardar más de lo que tolera una ráfaga. La capacidad reservada y la capacidad bajo demanda se combinan según el patrón de tráfico.",
                        "La observabilidad de la plataforma incluye utilización de GPU, memoria, temperatura, errores de CUDA, latencia de cola y tasa de aciertos de caché. Sin esas métricas, un problema de rendimiento se atribuye al modelo cuando en realidad hay una réplica saturada o un nodo con problemas. La plataforma es parte del producto: si falla, el modelo no existe para el usuario.",
                    ],
                },
            ],
            "brief": [
                "La API gestionada reduce operación; el autohospedaje da control y coste marginal",
                "Cuantización y destilación aceleran, pero pueden degradar la calidad en los límites",
                "El batching continuo y la caché de KV mejoran el rendimiento según el patrón de tráfico",
                "El autoescalado debe basarse en cola, tokens o latencia, no solo en CPU",
            ],
            "keys": [
                "Elige serving por volumen, latencia, datos y capacidad del equipo.",
                "Mide la calidad después de cuantizar o destilar, no antes.",
                "Dimensiona el autoescalado con métricas de inferencia, no de CPU.",
                "Mantén una ruta de respaldo y un contrato de salida común.",
                "Vigila GPU, cola y caché como parte de la salud del servicio.",
            ],
            "example": "Una empresa de medios sirve un modelo abierto para resumir artículos. Con una GPU y batching continuo atiende el tráfico diario, pero los picos de la mañana saturan la cola. Añaden una API externa como desbordamiento y escalan por profundidad de cola. El coste sube en los picos, pero la latencia se mantiene y el equipo deja de recibir alertas cada mañana.",
            "caution": "Comprar GPU para ahorrar en tokens puede salir caro si la utilización es baja. Una GPU infrautilizada cuesta lo mismo que una saturada; calcula el punto de equilibrio antes de migrar.",
            "search": "servir modelos api gestionada autohospedaje gpu cuantización destilación vllm tgi batching autoescalado capacidad",
        },
        {
            "id": "llmopsm6l3",
            "lnum": 3,
            "title": "Coste y capacidad",
            "minutes": 11,
            "lead": "El coste de un LLM no se mide por token, sino por tarea resuelta. Un modelo barato que requiere tres reintentos y una revisión humana puede ser más caro que uno caro que acierta a la primera. La economía unitaria es la brújula de la plataforma.",
            "diagram": ("bars", [("API", 0.35), ("Autohospedado", 0.62), ("Híbrido", 0.48)]),
            "caption": "Índice de coste relativo por mil tareas para tres arquitecturas. El autohospedaje solo gana cuando la utilización es alta y el equipo puede sostenerlo.",
            "sections": [
                {
                    "h": "La economía de una tarea",
                    "p": [
                        "El coste por petición incluye tokens de entrada, tokens de salida, llamadas a herramientas, recuperación, reintentos y almacenamiento. El coste por tarea incluye además las peticiones que no resolvieron nada y el tiempo humano dedicado a revisar o corregir. Si una tarea requiere 1,4 peticiones de media y un 10 % de revisión humana, el precio por token es solo una parte de la cuenta.",
                        "La fórmula útil es coste por resultado: coste total del sistema dividido entre tareas completadas con calidad aceptable. Esa cifra permite comparar arquitecturas y modelos que tienen precios y tasas de éxito distintas. También revela dónde invertir: reducir reintentos, mejorar la recuperación o acortar el prompt puede tener más impacto que negociar el precio por token.",
                        "El coste de oportunidad también cuenta. Un equipo que dedica semanas a optimizar un 5 % de la factura no está dedicando ese tiempo a mejorar la calidad o a lanzar una función. La optimización debe priorizar los componentes que dominan el gasto y las decisiones que cambian la arquitectura, no los microajustes de bajo impacto.",
                    ],
                },
                {
                    "h": "Enrutar para ahorrar sin perder calidad",
                    "p": [
                        "El enrutamiento consiste en asignar cada petición al modelo o flujo más adecuado. Una consulta simple puede resolverse con un modelo pequeño; una consulta compleja o de alto riesgo, con uno mayor. Un clasificador previo o el propio prompt pueden decidir la ruta. El ahorro puede ser notable, pero el enrutador introduce errores: si manda una consulta difícil al modelo pequeño, la calidad cae.",
                        "Un patrón habitual es el escalado en cascada: intentar con el modelo barato, comprobar la confianza o la validez de la respuesta y escalar al modelo mayor solo si es necesario. La comprobación puede ser determinista —formato, cita, longitud— o semántica. La cascada reduce coste medio y añade latencia a los casos que escalan. Hay que medir ambos efectos.",
                        "El enrutamiento también puede basarse en el usuario, el plan contratado o el contexto. Un usuario gratuito puede recibir un modelo más pequeño; uno de pago, uno mayor. Esa segmentación es legítima si se comunica y si la calidad mínima se mantiene. Lo que no es aceptable es degradar silenciosamente la calidad para ahorrar sin que el producto lo sepa.",
                    ],
                },
                {
                    "h": "Planificar la capacidad",
                    "p": [
                        "La capacidad se planifica con tres números: tráfico esperado, coste por unidad y margen de seguridad. El tráfico no es constante: tiene estacionalidad, picos y eventos. Un sistema dimensionado para la media se cae en el pico. Uno dimensionado para el máximo absoluto desperdicia recursos el resto del año. La mezcla de capacidad reservada y elástica es una decisión económica, no solo técnica.",
                        "Los presupuestos y las cuotas protegen al negocio. Un límite por usuario, por equipo o por tarea evita que un uso anómalo consuma el presupuesto de todos. También hay que vigilar el gasto por función y por cliente: un producto puede ser rentable en agregado y perder dinero en un segmento. La facturación por token no siempre refleja el valor entregado.",
                        "La revisión de coste debe ser periódica y compartida. Ingeniería aporta la telemetría; producto, el valor; finanzas, el margen. Juntos deciden si optimizar, cambiar de modelo, subir precio o retirar una función. Sin esa conversación, el coste se convierte en una sorpresa a final de trimestre y la calidad en la primera variable que se recorta.",
                    ],
                },
            ],
            "brief": [
                "El coste relevante es por tarea resuelta, no por token",
                "Reintentos, revisión humana y recuperación forman parte de la economía unitaria",
                "El enrutamiento y la cascada ahorran, pero introducen riesgo de calidad y latencia",
                "La capacidad se planifica con tráfico, coste unitario y margen de seguridad",
            ],
            "keys": [
                "Calcula coste por resultado, no solo coste por petición.",
                "Mide la tasa de éxito de cada ruta antes de ampliar el enrutamiento.",
                "Incluye revisión humana y reintentos en el coste total.",
                "Presupuesta por función y por cliente para detectar segmentos no rentables.",
                "Revisa coste, calidad y valor en la misma conversación.",
            ],
            "example": "Una plataforma educativa paga 0,02 dólares por consulta y pierde dinero con el plan gratuito. Al calcular el coste por tarea descubre que el 60 % de las consultas son preguntas frecuentes que pueden resolverse con caché y un modelo pequeño. Enrutan ese tráfico, reservan el modelo grande para tutorías y el coste por usuario cae un 45 % sin bajar la satisfacción.",
            "caution": "Bajar el coste recortando la calidad puede aumentar el coste total si los usuarios vuelven a preguntar, abandonan o requieren soporte humano. Mide siempre el efecto en la tarea, no solo en la factura.",
            "search": "coste tokens tarea economía unitaria enrutamiento cascada presupuesto capacidad planificación margen proveedor",
        },
    ],
    "quiz": {
        "id": "llmopsm6q",
        "title": "Cierre del módulo 06",
        "summary": [
            "La latencia se descompone en etapas y se mide por percentiles, no solo por media.",
            "Throughput y latencia compiten; el batching y la caché deben ajustarse al producto.",
            "API gestionada, autohospedaje e híbrido responden a volumen, control y capacidad del equipo.",
            "El coste se mide por tarea resuelta e incluye reintentos, revisión y recuperación.",
        ],
        "questions": [
            {
                "q": "¿Qué mide el tiempo hasta el primer token?",
                "options": [
                    "La duración total de la respuesta",
                    "La espera inicial antes de que el usuario vea el primer fragmento",
                    "El número de tokens de entrada",
                    "El coste de la petición",
                ],
                "answer": 1,
                "why": "Es la métrica clave de la latencia percibida en streaming: el usuario empieza a leer antes aunque la respuesta tarde en completarse.",
            },
            {
                "q": "¿Qué efecto tiene el batching en latencia y throughput?",
                "options": [
                    "Mejora ambos siempre",
                    "Puede mejorar el throughput y aumentar la latencia individual",
                    "Empeora ambos siempre",
                    "Solo afecta al coste",
                ],
                "answer": 1,
                "why": "Agrupar peticiones aprovecha mejor la GPU, pero cada petición puede esperar a que el lote se complete.",
            },
            {
                "q": "¿Cuándo suele tener sentido autohospedar un modelo?",
                "options": [
                    "Siempre que el modelo sea abierto",
                    "Cuando el volumen o los requisitos de datos justifican el coste operativo",
                    "Cuando no hay equipo de infraestructura",
                    "Cuando se quiere evitar evaluar el modelo",
                ],
                "answer": 1,
                "why": "El autohospedaje gana con utilización alta, control de datos o personalización; con volumen bajo, la API suele ser más económica.",
            },
            {
                "q": "¿Qué es el coste por tarea resuelta?",
                "options": [
                    "El precio por millón de tokens del proveedor",
                    "El coste total dividido entre tareas completadas con calidad aceptable",
                    "El coste de una GPU por hora",
                    "La suma de tokens de entrada y salida",
                ],
                "answer": 1,
                "why": "Incluye reintentos, herramientas, recuperación y revisión, y permite comparar arquitecturas con tasas de éxito distintas.",
            },
        ],
        "exercises": [
            "Descompón la latencia de una petición real en al menos cinco etapas y mide cuánto aporta cada una.",
            "Calcula el coste por tarea de dos arquitecturas con distinta tasa de éxito y distinto precio por token. ¿Cuál gana y con qué volumen?",
            "Diseña una política de enrutamiento para tres tipos de consulta y define la métrica que te diría si el enrutador se equivoca.",
        ],
        "search": "cierre módulo 06 latencia throughput serving gpu cuantización autoescalado coste enrutamiento capacidad",
    },
}
