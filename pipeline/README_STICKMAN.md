# Canal Roshi Stickman (@RoshiStickman) — Studio channel UCoVeDKEemaZ7o9cisXS5tyg
Videos en ESPAÑOL, 1 al día, de monitos de palitos (motor `pipeline/stickman.py`). Historial en `historial_roshi.md`.

## Formato
- Historias y "¿Qué pasaría si…?" narradas, 30–50 s de voz, 6–9 frases cortas. Gancho en el primer segundo, datos reales verificados con números,
  giro final y CTA "Sígueme para más historias" (NUNCA mencionar "palitos" ni "stickman" en la voz).
- Temas: cuerpo humano, psicología, historia, ciencia, récords, supervivencia, espacio, curiosidades del día a día. Variar categoría cada día.
- El stickman actúa lo que dice la voz: una escena por frase con una pose distinta (talk, walk, think, tired, nod, surprised, confused, point,
  celebrate, sad, shrug, sleep, run), y apoyos visuales: "counter" para números, "prop" (emoji Twemoji en el suelo), "bubble" (pensamiento),
  "fx" (zzz, ?, !, sweat, hearts), "title" en la primera escena, "bg" para cambiar el color de fondo en el giro, "cta": true en la última.
  Ejemplo completo: `pipeline/examples/stickman_dormir_*`. Descripción debe incluir "Emojis: Twemoji (CC-BY 4.0)".

## Pasos
1. `out/stick/voz.json` = {"es":{"lines":[...]}} (números en palabras) → `python3 pipeline/tts.py out/stick/voz.json` (crea out/voice_es.wav y out/durs_es.json)
2. `python3 pipeline/music.py <segundos+5> out/stick/music.wav <semilla>`
3. `python3 pipeline/stickman.py out/stick/render.json out/voice_es.wav out/durs_es.json out/stick/music.wav out/stick/x.mp4`
4. Revisar 6–8 fotogramas (que el contador no tape la cabeza, que props no tapen al personaje). Guardar en `videos/roshi/AAAA-MM-DD_<slug>.mp4`, commit, push.
5. Subir con el procedimiento de `pipeline/README.md` (sección Subida) en el canal UCoVeDKEemaZ7o9cisXS5tyg.
