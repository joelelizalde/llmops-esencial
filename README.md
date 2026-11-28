# LLMOps — Edición esencial en español

Manual de estudio estático (sin build para el lector y sin dependencias en el navegador) para llevar modelos de lenguaje de la demostración a la operación: fundamentos, marco LLMOps, aplicaciones, datos y contexto, evaluación, inferencia, coste, seguridad y gobierno.
Alineado temáticamente con *LLMOps: Managing Large Language Models in Production*, de Abi Aryan, pero con texto, ejemplos y diagramas originales.

## Qué incluye

- **21 lecciones** en **7 módulos** (3 lecciones y 1 evaluación por módulo), siguiendo el recorrido del libro: modelo → marco operativo → aplicaciones → datos → evaluación → plataforma → gobierno.
- Lectura continua: botón «Completar y seguir», navegación con ← y →, temario lateral siempre disponible.
- **7 evaluaciones** de 4 preguntas con explicaciones y **21 ejercicios** aplicados.
- Progreso guardado en `localStorage`, glosario con buscador y modo claro/oscuro.
- Buscador global con atajo `⌘K` / `Ctrl+K`.
- **21 diagramas originales** en SVG (flujo, capas, bucle, matriz, curva, latencia y barras).
- **68 términos** en el glosario.
- Manual en PDF: `LLMOps-Esencial.pdf` (54 páginas, 301 minutos de lectura).
- Tipografías locales (Fraunces + Inter), sin depender de Google Fonts.

## Estructura

```
index.html                        Portada y temario completo
llmopsm1l1.html … llmopsm7q.html  21 lecciones y 7 evaluaciones
glosario.html                     Glosario con búsqueda y filtro por letra
progreso.html                     Progreso por módulo
css/curso.css                     Diseño editorial responsive
js/curso.js                       Navegación, progreso, búsqueda y quizzes
assets/fonts/                     Tipografías locales
modulos/m01.py … m07.py           Contenido de cada módulo
contenido.py                      Reúne módulos, metadatos y glosario
build_site.py                     Generador del sitio
build_pdf.py                      Generador del PDF (WeasyPrint)
LLMOps-Esencial.pdf
```

## Módulos

1. **Del modelo a la producción** — qué es un LLM, arquitecturas y familias, criterios para elegir modelo.
2. **El marco LLMOps** — diferencias con MLOps, los cuatro objetivos, SLO/SLA/KPI, equipos y madurez.
3. **Aplicaciones y casos de uso** — RAG, traducción, voz, recomendación y sistemas agénticos.
4. **Datos y contexto** — ingeniería de datos, fragmentación e índices, prompts, ajuste y grafos.
5. **Evaluación** — límites de las métricas clásicas, conjuntos dorados, jueces, producción y red teaming.
6. **Inferencia y plataforma** — latencia, serving, GPU, cuantización, autoescalado, coste y capacidad.
7. **Operación, gobierno y futuro** — observabilidad, seguridad y privacidad, madurez y carrera.

## Correspondencia con el libro

| Bloque | Tema | Lección |
|---|---|---|
| 01 | Qué es un modelo de lenguaje | `llmopsm1l1` |
| 02 | Arquitecturas y familias | `llmopsm1l2` |
| 03 | Elegir modelo sin enamorarse | `llmopsm1l3` |
| 04 | Por qué MLOps no basta | `llmopsm2l1` |
| 05 | Los cuatro objetivos | `llmopsm2l2` |
| 06 | Equipos, roles y madurez | `llmopsm2l3` |
| 07 | Conocimiento y recuperación | `llmopsm3l1` |
| 08 | Lenguaje, voz y recomendación | `llmopsm3l2` |
| 09 | Agentes y sistemas agénticos | `llmopsm3l3` |
| 10 | Ingeniería de datos para LLM | `llmopsm4l1` |
| 11 | Fragmentar, indexar y recuperar | `llmopsm4l2` |
| 12 | Contexto, prompts y adaptación | `llmopsm4l3` |
| 13 | Por qué evaluar es distinto | `llmopsm5l1` |
| 14 | Métodos y conjuntos de evaluación | `llmopsm5l2` |
| 15 | Evaluación en producción y red teaming | `llmopsm5l3` |
| 16 | Latencia y rendimiento | `llmopsm6l1` |
| 17 | Servir modelos | `llmopsm6l2` |
| 18 | Coste y capacidad | `llmopsm6l3` |
| 19 | Observabilidad y fiabilidad | `llmopsm7l1` |
| 20 | Seguridad, privacidad y gobierno | `llmopsm7l2` |
| 21 | Madurez, carrera y futuro | `llmopsm7l3` |

El PDF disponible es la edición Early Release de enero de 2025: incluye los capítulos 1, 2 y 10. Los capítulos 3–9 (ingeniería de datos, despliegue API-first, adaptación al dominio, aplicaciones, evaluación, gobernanza y escalado de hardware) aún no estaban disponibles en el material de origen. El curso cubre esos temas con contenido original y práctico, sin reproducir el libro.

## Regenerar

```bash
python3 build_site.py          # solo el sitio
python3 build_site.py --pdf    # sitio + manual en PDF
```

El PDF se compone con WeasyPrint (probado con 70.x) a partir del mismo contenido y las mismas fuentes.

## Añadir o editar contenido

Cada módulo vive en `modulos/mNN.py` y expone un diccionario `MODULE`:

- `num`, `title`, `sub`
- `lessons`: lista de lecciones con `id`, `lnum`, `title`, `minutes`, `lead`, `diagram`, `caption`, `sections`, `brief`, `keys`, `example`, `caution`, `search`.
- `quiz`: `id`, `title`, `summary`, `questions`, `exercises`, `search`.

Los diagramas se declaran como tuplas: `("flow", [...])`, `("stack", [...])`, `("loop", [...])`, `("matrix", {...})`, `("curve", {...})`, `("latency", {...})` o `("bars", [...])`.
Al cambiar contenido, vuelve a ejecutar `build_site.py --pdf` para regenerar páginas y PDF.

## Atajos

| Tecla | Acción |
|---|---|
| ← / → | Lección anterior / siguiente |
| `C` | Marcar la página actual como completada |
| `/` o `⌘K` | Abrir el buscador |
| `Esc` | Cerrar buscador o menú |
| `?` | Recordatorio de atajos |

## Datos locales

El progreso y el tema se guardan solo en el navegador:

- `llmops_progress_v1`
- `llmops_theme`

El objeto global del curso es `window.LLMOPS`. No se envía nada a un servidor.

## Publicar en GitHub Pages

1. Crea un repositorio con el contenido de esta carpeta en la raíz.
2. **Settings → Pages → Deploy from a branch → main → / (root)**.
3. El sitio quedará en `https://<usuario>.github.io/<repositorio>/`.

No subas claves ni tokens al repositorio: el curso es estático y no necesita credenciales.

## Créditos

Manual original de estudio en español, alineado con los temas de *LLMOps: Managing Large Language Models in Production*, de Abi Aryan (O'Reilly, 2025).
No reproduce el texto ni las figuras del libro. Uso educativo.
