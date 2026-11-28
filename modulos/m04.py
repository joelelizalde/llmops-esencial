MODULE = {
    "num": "04",
    "title": "Datos y contexto",
    "sub": "Preparar el corpus, recuperar la evidencia y decidir cuándo adaptar el modelo",
    "lessons": [
        {
            "id": "llmopsm4l1",
            "lnum": 1,
            "title": "Ingeniería de datos para LLM",
            "minutes": 11,
            "lead": "En los modelos generativos, el dato no es un detalle previo: es parte del producto. Un corpus duplicado, tóxico o desactualizado produce respuestas peores aunque el modelo sea excelente. La ingeniería de datos para LLM consiste en convertir materia prima heterogénea en un conjunto útil, seguro y reproducible.",
            "diagram": ("stack", ["Recolección", "Limpieza", "Filtrado", "Mezcla", "Versionado"]),
            "caption": "Cada capa elimina ruido y añade criterio. La última —versionado— es la que permite explicar por qué el sistema respondía distinto la semana pasada.",
            "sections": [
                {
                    "h": "Del corpus bruto al dataset útil",
                    "p": [
                        "La recolección define el techo del sistema. Si faltan documentos clave, ningún prompt los inventará; si sobran documentos obsoletos, competirán con los vigentes. La primera tarea es inventariar las fuentes, entender quién las posee, con qué frecuencia cambian y qué restricciones legales tienen. Un catálogo de fuentes con dueño y fecha de actualización vale más que un volcado masivo.",
                        "La limpieza convierte formatos dispares en texto utilizable: extrae texto de PDF, elimina cabeceras y pies repetidos, normaliza codificaciones, separa metadatos y descarta contenido vacío o corrupto. En este paso se detectan también problemas de estructura: tablas que pierden columnas, imágenes con texto incrustado, fórmulas que se convierten en ruido. La calidad de la extracción determina la calidad de todo lo que viene después.",
                        "La deduplicación es especialmente importante en LLM. Los duplicados exactos inflan el índice y sesgan la recuperación; los casi duplicados —la misma política en cinco versiones— hacen que el sistema cite la versión equivocada. Además del texto, hay que deduplicar metadatos y decidir qué versión es la canónica. Un buen pipeline conserva la historia, pero solo indexa la versión vigente.",
                    ],
                },
                {
                    "h": "Calidad, diversidad y seguridad",
                    "p": [
                        "Un dataset útil no es solo limpio: es representativo. Si el corpus solo contiene documentos de un departamento, el asistente responderá bien a ese departamento y mal al resto. La diversidad se mide por cobertura de temas, idiomas, formatos y tipos de usuario. También por la distribución de longitudes: documentos muy largos y muy cortos plantean problemas distintos de fragmentación.",
                        "El filtrado de toxicidad y contenido sensible protege al usuario y al negocio. No basta con eliminar insultos evidentes; hay que detectar sesgos, datos personales, información confidencial y contenido que no debería usarse para responder. La anonimización y el enmascaramiento reducen el riesgo, pero pueden destruir la utilidad si se aplican sin criterio. La pregunta es qué dato necesita el sistema para responder y cuál puede eliminarse sin perder calidad.",
                        "Los datos sintéticos son una herramienta cada vez más común para aumentar cobertura o proteger privacidad. Pueden generar ejemplos de conversaciones, preguntas o casos límite que no existen en el corpus real. El riesgo es introducir errores y sesgos del generador, o crear una falsa sensación de diversidad. Un dataset sintético debe validarse contra casos reales y documentarse como tal.",
                    ],
                },
                {
                    "h": "Versionado y linaje",
                    "p": [
                        "Un pipeline de datos sin versionado es un experimento irrepetible. Hay que registrar qué fuentes se usaron, qué filtros se aplicaron, qué versión del tokenizador y del modelo de embeddings se empleó y cuándo se generó el índice. Sin ese linaje, cuando una respuesta cambia no se sabe si fue el modelo, el prompt, el documento o la fragmentación.",
                        "El versionado debe cubrir también los permisos. Un documento puede ser público hoy y restringido mañana; el índice tiene que reflejarlo. La forma más segura es filtrar por permisos antes de recuperar, no después de generar. Si el fragmento restringido entra en el contexto, ya se ha producido una fuga aunque la respuesta final no lo mencione.",
                        "Por último, define una política de retención y borrado. Los datos personales no deberían vivir indefinidamente en índices y logs. Un proceso periódico de revisión, actualización y eliminación mantiene el corpus sano y demuestra cumplimiento. La ingeniería de datos para LLM no termina cuando el índice se construye: empieza de nuevo con cada cambio.",
                    ],
                },
            ],
            "brief": [
                "La recolección y la extracción determinan el techo de calidad del sistema",
                "Deduplicar y elegir la versión canónica evita citas obsoletas y sesgos de recuperación",
                "Diversidad, toxicidad, privacidad y datos sintéticos exigen criterios explícitos",
                "Versionar fuentes, filtros, índices y permisos permite explicar y revertir cambios",
            ],
            "keys": [
                "Documenta cada fuente con dueño, fecha y restricciones.",
                "Mide la calidad de la extracción antes de culpar al modelo.",
                "Deduplica exactos y casi duplicados, y marca la versión vigente.",
                "Filtra permisos y datos sensibles antes de construir el contexto.",
                "Versiona el corpus y el índice como versionas el código.",
            ],
            "example": "Un hospital quiere un asistente sobre protocolos clínicos. El corpus contiene tres versiones del mismo protocolo, dos de ellas obsoletas. El asistente cita la dosis antigua en una prueba. El equipo añade metadatos de vigencia, elimina las versiones antiguas del índice y conserva el histórico solo para auditoría. La respuesta mejora sin tocar el modelo.",
            "caution": "Más datos no significan mejor calidad. Un corpus enorme y ruidoso puede recuperar fragmentos peores que un corpus pequeño, curado y actualizado.",
            "search": "datos corpus recolección limpieza deduplicación toxicidad diversidad privacidad anonimización datos sintéticos versionado linaje",
        },
        {
            "id": "llmopsm4l2",
            "lnum": 2,
            "title": "Fragmentar, indexar y recuperar",
            "minutes": 11,
            "lead": "La recuperación es el corazón de RAG y la parte que más se subestima. Un buen modelo con un mal índice responde con seguridad sobre el fragmento equivocado. Fragmentar, indexar y reordenar son decisiones de diseño que se miden por separado y se ajustan con datos.",
            "diagram": ("flow", ["Documento", "Fragmento", "Embedding", "Índice", "Top-k"]),
            "caption": "La cadena de recuperación transforma un documento en una lista corta de evidencia. Cada eslabón puede perder la señal que el generador necesita.",
            "sections": [
                {
                    "h": "Fragmentar sin romper el significado",
                    "p": [
                        "Un fragmento es la unidad que se indexa y se recupera. Si es demasiado grande, contiene varias ideas y el modelo recibe ruido; si es demasiado pequeño, pierde el contexto que da sentido a una frase. La estrategia más robusta respeta la estructura del documento: secciones, cláusulas, apartados o párrafos completos, con un tamaño máximo y un solapamiento que preserve las transiciones.",
                        "El solapamiento ayuda a que una idea que cruza el límite aparezca en ambos fragmentos, pero multiplica el almacenamiento y puede duplicar resultados. La alternativa es enriquecer cada fragmento con metadatos: título del documento, sección, fecha, autor, idioma y permisos. Esos metadatos permiten filtrar antes de buscar y citar con precisión después.",
                        "No existe un tamaño universal. Un contrato necesita cláusulas completas; un manual técnico, pasos con su contexto; una conversación, turnos con sus réplicas. La forma correcta de elegir es probar varias estrategias contra un conjunto de preguntas reales y medir si el fragmento relevante aparece en los primeros resultados. La intuición sirve para empezar; la medición decide.",
                    ],
                },
                {
                    "h": "Índices y búsqueda",
                    "p": [
                        "Un índice vectorial almacena embeddings y permite encontrar los fragmentos más cercanos a la consulta. La búsqueda semántica capta paráfrasis y sinónimos, pero puede fallar con códigos, números de referencia o nombres propios que no aparecen en el entrenamiento del modelo de embeddings. La búsqueda léxica, como BM25, es mejor para coincidencias exactas y términos raros.",
                        "La búsqueda híbrida combina ambas señales y suele mejorar la cobertura. Después, un reordenador evalúa los candidatos con un modelo más costoso y prioriza los que realmente responden a la pregunta. El reordenador añade latencia, así que se aplica a una lista corta, no a todo el corpus. El resultado final es un pequeño conjunto de fragmentos que se inserta en el contexto.",
                        "La calidad del embedding depende del dominio y del idioma. Un modelo entrenado en inglés puede funcionar aceptablemente en español, pero pierde matices técnicos. Conviene evaluar varios modelos con preguntas reales y medir la tasa de acierto en el top-k. Cambiar de modelo de embeddings obliga a reconstruir el índice y a repetir la evaluación; no es un cambio de configuración inocuo.",
                    ],
                },
                {
                    "h": "Permisos y mantenimiento",
                    "p": [
                        "La recuperación debe respetar los permisos del usuario. Lo más seguro es filtrar los documentos antes de calcular la similitud o justo después, pero siempre antes de construir el contexto. Si el filtro se aplica solo a la respuesta final, el modelo ya ha visto información que no debería y puede filtrarla en una cita, un resumen o una alucinación.",
                        "El índice envejece. Los documentos cambian, se añaden nuevos y se retiran otros. Un proceso de actualización incremental debe detectar cambios, reindexar solo lo necesario y mantener la coherencia entre versiones. También hay que monitorizar la salud del índice: número de fragmentos, duplicados, documentos sin metadatos, consultas sin resultados y latencia de búsqueda.",
                        "La evaluación de la recuperación usa métricas como el acierto en el top-k, el recall y la precisión. Pero la métrica que más importa es la que conecta con la respuesta: ¿el fragmento recuperado contenía la información necesaria para responder correctamente? Un sistema puede tener un recall alto y seguir generando respuestas malas si el fragmento correcto queda enterrado entre ruido.",
                    ],
                },
            ],
            "brief": [
                "El fragmento debe respetar la estructura y caber en el contexto sin perder sentido",
                "Los metadatos permiten filtrar, citar y mantener permisos",
                "La búsqueda híbrida y el reordenador mejoran la cobertura y la precisión",
                "El índice se mantiene, se evalúa y se reconstruye cuando cambia el modelo de embeddings",
            ],
            "keys": [
                "Prueba varias estrategias de fragmentación con preguntas reales.",
                "Añade metadatos de origen, fecha y permisos a cada fragmento.",
                "Combina búsqueda léxica y semántica cuando el dominio lo requiera.",
                "Filtra permisos antes de insertar evidencia en el contexto.",
                "Mide la recuperación por separado de la generación.",
            ],
            "example": "Un equipo de soporte técnico indexa su base de conocimiento con fragmentos de 800 tokens y sin solapamiento. Las preguntas que cruzan dos pasos de un procedimiento fallan. Cambian a fragmentos por sección, añaden el título del artículo como metadato y un reordenador. La tasa de respuestas correctas sube del 71 % al 88 % sin cambiar el modelo generador.",
            "caution": "Reindexar todo el corpus cada vez que cambia un documento es caro y lento; no reindexar nunca produce respuestas obsoletas. Diseña actualización incremental desde el principio.",
            "search": "fragmentación chunking embeddings índice vectorial búsqueda híbrida bm25 reordenación top-k permisos reindexación",
        },
        {
            "id": "llmopsm4l3",
            "lnum": 3,
            "title": "Contexto, prompts y adaptación",
            "minutes": 11,
            "lead": "El contexto es el espacio donde el modelo recibe instrucciones, evidencia, ejemplos e historial. Diseñarlo bien suele aportar más que cambiar de modelo. Cuando el contexto no basta, la adaptación del modelo ofrece otra vía, pero es más cara y más difícil de mantener de lo que parece.",
            "diagram": ("matrix", {"rows": ["Prompt", "RAG", "PEFT", "Fine-tuning"], "cols": ["Coste", "Datos", "Control", "Latencia"], "mark": 2}),
            "caption": "Las técnicas de adaptación se ordenan por coste y control. No son alternativas excluyentes: muchas aplicaciones combinan prompt, recuperación y un ajuste ligero.",
            "sections": [
                {
                    "h": "El contexto como diseño",
                    "p": [
                        "Un prompt útil tiene estructura: rol, objetivo, restricciones, evidencia, formato de salida y criterios de parada. El rol orienta el tono; el objetivo define qué debe lograr; las restricciones evitan atajos; la evidencia acota el conocimiento; el formato hace que la salida sea consumible por el resto del sistema. Cuanto más claro es el contrato, menos depende el resultado de la suerte.",
                        "El prompt del sistema no es el único texto que importa. El historial de conversación, los resultados de herramientas y los documentos recuperados compiten por el mismo espacio. Un contexto largo no es automáticamente mejor: la información irrelevante distrae y aumenta el coste. La selección, el resumen y el orden son operaciones editoriales que deben probarse como cualquier otra pieza.",
                        "Los ejemplos, o few-shot, son una forma eficaz de fijar formato y criterio. Pero los ejemplos sesgan: si todos son casos fáciles, el modelo no aprenderá a manejar los límites; si son demasiado largos, consumirán el presupuesto. Conviene incluir casos representativos, un ejemplo de negativa y, cuando sea posible, la razón de la respuesta correcta.",
                    ],
                },
                {
                    "h": "Cuándo ajustar el modelo",
                    "p": [
                        "El ajuste fino supervisado enseña al modelo un comportamiento con ejemplos de entrada y salida. Es útil cuando el formato es muy específico, el dominio tiene un vocabulario propio o el prompt no logra estabilizar la conducta. También puede reducir el tamaño del prompt y la latencia, porque el modelo interioriza parte de las instrucciones. A cambio, exige datos de calidad, evaluación rigurosa y un proceso para reajustar cuando cambie el dominio.",
                        "El ajuste completo de todos los parámetros es caro y poco frecuente en aplicaciones empresariales. Las técnicas parametralmente eficientes, como LoRA o los adaptadores, entrenan un pequeño conjunto de pesos adicionales y dejan el modelo base intacto. Eso reduce coste y permite mantener varios adaptadores para distintas tareas. Sigue siendo necesario evaluar y versionar cada adaptador como un artefacto más.",
                        "La decisión entre prompt, RAG y ajuste no es una moda. Si el problema es falta de conocimiento actualizado, RAG es la respuesta. Si el problema es formato o estilo, el prompt y los ejemplos suelen bastar. Si el problema es una conducta compleja y estable, el ajuste puede ayudar. Y si el problema es que el modelo no razona lo suficiente, quizá haya que cambiar de modelo antes que ajustarlo.",
                    ],
                },
                {
                    "h": "Grafos de conocimiento y contexto estructurado",
                    "p": [
                        "No toda la información es texto libre. Un grafo de conocimiento representa entidades y relaciones de forma explícita: cliente, pedido, producto, incidencia, responsable. Esa estructura permite responder preguntas que requieren agregar o conectar hechos, como «qué incidencias abiertas afectan a clientes de este segmento». El modelo puede generar la consulta y usar el resultado como evidencia.",
                        "Combinar recuperación textual con consultas estructuradas reduce errores en dominios donde las relaciones importan. También mejora la explicabilidad: la respuesta puede apoyarse en una ruta del grafo, no solo en un fragmento de texto. El coste es mantener el grafo actualizado y diseñar un esquema que no se degrade con el uso.",
                        "La adaptación más robusta suele ser híbrida: instrucciones claras, recuperación de evidencia, herramientas para consultar sistemas de registro y, solo cuando hace falta, un ajuste ligero. Cada capa añade complejidad; añádela solo cuando la anterior no alcance el umbral medido. La simplicidad operativa es una ventaja competitiva, no un defecto.",
                    ],
                },
            ],
            "brief": [
                "El contexto se diseña: rol, objetivo, restricciones, evidencia, formato y parada",
                "Más contexto no es mejor; la selección y el orden afectan calidad y coste",
                "El ajuste fino sirve para conducta y formato; RAG, para conocimiento actualizado",
                "Las técnicas eficientes reducen coste, pero siguen exigiendo datos y evaluación",
            ],
            "keys": [
                "Escribe el contrato de salida antes de iterar el prompt.",
                "Incluye ejemplos representativos y un caso de negativa.",
                "Elige RAG para conocimiento cambiante y ajuste para conducta estable.",
                "Prueba LoRA antes que un ajuste completo si necesitas personalización.",
                "Combina texto y estructura cuando las relaciones sean parte de la pregunta.",
            ],
            "example": "Una empresa de seguros quiere que el asistente responda con el tono de la marca y cite la póliza. Prueba un prompt con ejemplos y recuperación; la calidad sube, pero el formato de las citas varía. Entrena un adaptador LoRA con 400 respuestas revisadas y reduce el prompt a la mitad. El formato se estabiliza y el coste por respuesta baja un 30 %.",
            "caution": "Ajustar un modelo con datos generados por el propio modelo puede amplificar sus errores. Valida el conjunto de entrenamiento con personas y mantenlo separado del conjunto de evaluación.",
            "search": "contexto prompt sistema few-shot ejemplos ajuste fino lora peft rag grafo conocimiento adaptación formato",
        },
    ],
    "quiz": {
        "id": "llmopsm4q",
        "title": "Cierre del módulo 04",
        "summary": [
            "El corpus se cura, deduplica, filtra y versiona; su calidad determina el techo del sistema.",
            "La fragmentación, el índice y la búsqueda híbrida se eligen con preguntas reales y métricas.",
            "Los permisos se filtran antes de construir el contexto, no después de generar.",
            "Prompt, RAG y ajuste resuelven problemas distintos y se combinan según la evidencia.",
        ],
        "questions": [
            {
                "q": "¿Por qué es importante la deduplicación en un corpus para LLM?",
                "options": [
                    "Para que el índice ocupe menos en disco únicamente",
                    "Para evitar sesgos de recuperación y citas de versiones obsoletas",
                    "Para que el modelo tenga más parámetros",
                    "Para eliminar la necesidad de evaluar",
                ],
                "answer": 1,
                "why": "Los duplicados compiten entre sí y pueden hacer que el sistema cite la versión equivocada o sobrerrepresente un tema.",
            },
            {
                "q": "¿Qué ventaja aporta la búsqueda híbrida frente a la puramente semántica?",
                "options": [
                    "Elimina la necesidad de embeddings",
                    "Mejora la cobertura de códigos, nombres propios y coincidencias exactas",
                    "Reduce el corpus automáticamente",
                    "Hace que el modelo sea más grande",
                ],
                "answer": 1,
                "why": "La señal léxica complementa a la semántica en términos raros o identificadores que el embedding no representa bien.",
            },
            {
                "q": "¿Cuándo tiene más sentido usar RAG en lugar de ajuste fino?",
                "options": [
                    "Cuando el conocimiento cambia con frecuencia y necesita citas",
                    "Cuando se quiere cambiar el estilo de la marca",
                    "Cuando el modelo es demasiado pequeño",
                    "Cuando no hay documentos disponibles",
                ],
                "answer": 0,
                "why": "RAG permite actualizar el conocimiento sin reentrenar y conservar la trazabilidad de la fuente, algo que el ajuste no garantiza.",
            },
            {
                "q": "¿Qué debe ocurrir antes de insertar fragmentos en el contexto?",
                "options": [
                    "Traducirlos todos al inglés",
                    "Filtrar por permisos y comprobar la vigencia de la evidencia",
                    "Resumirlos con otro modelo siempre",
                    "Eliminar los metadatos para ahorrar tokens",
                ],
                "answer": 1,
                "why": "Si un fragmento restringido o caducado entra en el contexto, ya se ha producido una fuga o una respuesta obsoleta aunque no se cite.",
            },
        ],
        "exercises": [
            "Audita un corpus real: cuenta duplicados, documentos sin fecha, versiones contradictorias y fuentes sin dueño. Propón un plan de limpieza en tres fases.",
            "Diseña tres estrategias de fragmentación para el mismo documento y define cómo medirías cuál recupera mejor la evidencia.",
            "Elige una tarea y justifica con datos si usarías prompt, RAG, LoRA o una combinación. Escribe el criterio de éxito y el coste esperado.",
        ],
        "search": "cierre módulo 04 datos corpus fragmentación índice búsqueda permisos prompt rag ajuste lora contexto",
    },
}
