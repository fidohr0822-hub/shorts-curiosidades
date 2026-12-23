# Pipeline diario de Shorts (ES + EN)

> **AVISO 23 DIC 2026 (pedido de Fido): la producción y la subida ahora se hacen DESDE LA NUBE (Claude Duet), no desde el PC.**
> La tarea programada del PC NO debe renderizar, subir ni programar videos. Si corre, solo debe terminar sin hacer nada
> (como mucho, anotar en historial.md que corrió). Así no se suben videos repetidos. Detalle en historial.md ("SUBIDA DESDE LA NUBE").


Canales: ES @DatoCuriosoAlDia (Studio channel UCQSD9jhIpHl4LdaPR8BL8vQ) · EN @CuriousFactADay (Studio channel UCoVeDKEemaZ7o9cisXS5tyg).

## REGLAS DESDE EL 23 DIC 2026 (Fido aprobó; mandan sobre el resto de este archivo)
Datos del canal (vistas al 23 dic): ganan los datos raros de animales o del cuerpo con un número pequeño en la 1.ª frase
(pulpo 3 corazones 2.000; ballena 2 latidos/min 1.500; crecerías 5 cm 1.500; Marte azul, 11 días sin dormir, mitos dinosaurios 1.400).
Pierden las comparaciones con números gigantes y la historia de instituciones/tecnología (Sol vs Tierra 289; Harvard vs Oxford 304;
caer en Júpiter 335; lágrimas en el espacio 335; primer mensaje de internet 459). Lo que decide es cuánta gente se queda en el 1.er segundo
(52-60 % en los buenos vs 22-44 % en los malos), no la duración.
Afuera (otros canales en español, 23 dic): Instructivo Humano (34 videos) 1,7 M "¡Estuviste dentro de tu abuela!" y 1,2 M "Tus células viven
en tu mamá hasta 27 años"; "¿Qué le pasa a tu cuerpo si dejas el alcohol hoy?" 568 K; "una tapita te salva de ahogarte" 146 K;
"Por qué en Chile se dice Viejito Pascuero" 142 K. Los "¿qué pasaría si desapareciera la Luna / la Tierra sin aire?" en dibujo plano: 500-1.500.
Copiamos FORMATO, estructura, ritmo y estilo de gancho; los guiones, la voz y los dibujos son SIEMPRE nuestros (nada de texto, audio ni imágenes de otros canales).
1. La 1.ª frase habla de TI: "tú / tu cuerpo / tu mamá / tu casa" (o un animal con un dato que se pueda imaginar). Un número pequeño y concreto
   ("3 corazones", "5 cm", "14 días"), nunca cifras gigantes (millones de km, megavatios, millones de Tierras).
2. Formatos que sí: "Te mintieron sobre…" (MITO), dato raro de animal, dato de tu cuerpo, HISTORIA ¿POR QUÉ? de algo que te pasa a ti,
   y el NUEVO "TU CUERPO DÍA A DÍA": "¿Qué le pasa a tu cuerpo si…?" con etiqueta arriba "DÍA 1", "DÍA 3", "DÍA 7"… (tag en top5.py).
3. Formatos que NO: ¿qué pasaría si…? de espacio genérico (Luna, agujeros negros, caer en planetas), X vs Y de números gigantes,
   historia de universidades/inventos/internet. Espacio solo si toca tu cuerpo o algo que puedas ver (ej. atardecer azul en Marte).
4. Objetos de todos los días ("para qué sirve esto que tienes en la mano") y temas de temporada o de Latinoamérica (Navidad, Año Nuevo,
   costumbres de nuestros países) cuando haya fecha cerca.
5. hook_text = la misma 1.ª frase, máx. 2 líneas de ≤ 18 caracteres; título = esa frase con 1-2 palabras en MAYÚSCULAS.
6. Último dato = giro que te involucra ("igual que tú con tu mejor amigo", "ya sabes a quién culpar"), antes del CTA.
Cola actual y descartados: ver historial.md ("COLA REORDENADA 23 DIC"). Guiones nuevos en pipeline/examples/mes/semana3.py
(renderizar con: python3 pipeline/examples/mes/lote_mes.py semana3 [clave]).

## Formatos (rotar; nunca el mismo formato dos veces seguidas; top 5 ≈ la mitad de los videos)
- TOP 5 en cuenta regresiva (40–60 s): ver abajo.
- DATO ÚNICO a fondo (25–35 s): un dato impactante explicado en 4–6 escenas (como el pulpo/Venus).
- MITO vs REALIDAD (30–45 s): 3 mitos populares desmentidos con datos ("tag": "MITO"/"REALIDAD").
- ¿QUÉ PASARÍA SI…? (30–45 s): escenario hipotético explicado con ciencia real y verificable.
- TU CUERPO DÍA A DÍA (30–40 s): "¿Qué le pasa a tu cuerpo si…?" con contador DÍA 1 → DÍA 30 en el tag (formato nuevo, 23 dic).
- X vs Y (30–45 s): comparación de dos cosas (animales, planetas, países, inventos) en 3–4 rondas con números.
Todos se hacen con pipeline/top5.py: en las escenas "rank" es opcional; sin rank se puede usar "tag" (texto arriba, ej. "MITO", "RONDA 1") y "badge_top"/"badge_big" son opcionales.


## GANCHO Y DURACIÓN (lo más importante, según las estadísticas del canal)
- Duración objetivo: 25–40 s de voz. Mejor corto y muy bueno que largo. Si un top 5 no cabe, haz top 3.
- La PRIMERA frase (≤ 2 s, máx. 8–9 palabras) decide todo. Debe ser una afirmación chocante o una pregunta que obligue a quedarse,
  NUNCA una introducción ("Hoy te voy a contar…", "¿Sabías que…?" genérico). Ejemplos del estilo:
  "Este animal tiene 3 corazones… y uno se apaga.", "Tu cuerpo hace esto cada noche y no lo sabes.", "Si la Luna desapareciera, esto pasaría en 1 día."
- Abre un bucle: promete algo que solo se resuelve al final ("…y el último es el más raro"), y cúmplelo.
- El texto grande de arriba (hook_text) debe aparecer desde el primer fotograma y decir lo mismo que la primera frase, corto (≤ 5 palabras).
  En top5.py ya no hay fundido de entrada; usa "|" en hook_text para partirlo en 2 líneas grandes (ej. "CLEOPATRA:|MÁS CERCA DEL IPHONE").
- En la voz escribe los nombres en inglés como se pronuncian (ej. "aifón" para iPhone); en pantalla, la forma normal.
- Primer fotograma con imagen fuerte y en movimiento (emoji grande, mapa con zoom), nunca una pantalla vacía.
- Cada 2–4 s algo cambia en pantalla (nueva escena, número, badge). Cero relleno: cada frase aporta un dato.
- Antes de renderizar, revisa el guion y pregúntate: ¿alguien que va pasando rápido se detendría con la primera frase? Si no, reescríbela.

## Personajes (rotar)
En el spec de render poner "mascot": "bombi" | "bit" | "michi" (dibujados en pipeline/mascots.py).
- michi (gato curioso): animales, naturaleza, océanos, dinosaurios.
- bit (robot): tecnología, inventos, espacio, ciencia.
- bombi (bombillo): cuerpo humano, historia, comida, mitos, países y temas generales.
No repetir el personaje del video anterior (si el tema empata, prioriza la rotación). Anotarlo en historial.md.

## Formato TOP 5 en cuenta regresiva ("5 cosas que no sabías de…", "5 países que…")
- Gancho (#1 te va a sorprender) → #5 → #4 → #3 → #2 → #1 → giro final → CTA. 40–60 s de voz.
- Si el tema es de países/lugares: usar `pipeline/top5.py` (mapas con zoom, país resaltado, aro rojo, badge con el dato, mascota explorador, subtítulos amarillos).
  Ejemplo completo en `pipeline/examples/top5_sin-ejercito_*` (spec de voz + spec de render por idioma). Nombres de país = campo NAME de pipeline/data/countries.geojson.
- Si el tema NO es geográfico (animales, cuerpo humano, espacio, comida, tecnología, historia, récords, inventos…): usar también `pipeline/top5.py`
  con escenas `emoji_grid` (gancho) y `emoji` (cada puesto), eligiendo un color de fondo distinto por escena. Los emojis son Twemoji (código hex, ej. 1f419 = pulpo;
  lista en https://github.com/jdecked/twemoji/tree/main/assets/svg). Licencia CC-BY 4.0: añadir "Emojis: Twemoji (CC-BY 4.0)" al final de la descripción.
- Se pueden mezclar escenas de mapa y de emoji en el mismo video.
- VARIEDAD: máximo 2 videos de países/mapas por semana; el resto de otros temas. Revisa historial.md para alternar categorías.

## Pasos
1. Setup: `pip install --break-system-packages kokoro-onnx soundfile` y descargar a `models/`:
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx -> models/kokoro.onnx
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin -> models/voices.bin
2. `out/spec.json` = {"es":{"lines":[...]}, "en":{"lines":[...]}} (números en palabras) → `python3 pipeline/tts.py out/spec.json`
3. `python3 pipeline/music.py <segundos+5> out/music.wav <semilla>`
4. `python3 pipeline/top5.py out/render_es.json out/voice_es.wav out/durs_es.json out/music.wav out/x_es.mp4` (igual EN). NO correr ES y EN en paralelo (memoria).
5. Revisar 4–8 fotogramas, guardar en `videos/AAAA-MM-DD_<slug>_<lang>.mp4`, commit y push.

## Subida (desde el navegador integrado del PC de Fido; la API de YouTube da rate-limit)
Herramientas mcp__remote-devices__Claude_Browser__*. Por cada idioma:
1. navigate a https://studio.youtube.com/channel/<CHANNEL_ID>/videos/upload?d=ud y esperar ~6 s.
2. javascript_exec (buscar inputs dentro de shadow DOM):
   function q(root,sel){let r=[];const w=(n)=>{if(!n)return;if(n.querySelectorAll){n.querySelectorAll(sel).forEach(e=>r.push(e));n.querySelectorAll('*').forEach(e=>{if(e.shadowRoot)w(e.shadowRoot)})}};w(root);return r}
   const fi=q(document,'input[type=file]').filter(e=>(e.accept||'').includes('video')||e.name==='Filedata');
   const b=await (await fetch('https://raw.githubusercontent.com/fidohr0822-hub/shorts-curiosidades/main/videos/<ARCHIVO>')).blob();
   const dt=new DataTransfer(); dt.items.add(new File([b],'v.mp4',{type:'video/mp4'})); fi[0].files=dt.files; fi[0].dispatchEvent(new Event('change',{bubbles:true}));
3. Screenshot. Clic en el campo Título, ctrl+a, escribir título. Ojo: al escribir #shorts en el título se abre un desplegable de hashtags que tapa la Descripción; hacer clic en la Descripción, screenshot para confirmar el foco, y luego escribir. Clic en el campo Descripción (confirmar con screenshot que quedó escrita), escribir descripción.
4. javascript_exec: q(document,'tp-yt-paper-radio-button[name=VIDEO_MADE_FOR_KIDS_NOT_MFK]')[0].click(); luego 3 veces q(document,'#next-button')[0].click() con 2 s de espera;
   q(document,'tp-yt-paper-radio-button[name=PUBLIC]')[0].click(); q(document,'#done-button')[0].click(); esperar 6 s y leer el link youtube.com/shorts/... de los <a>.

## PROGRAMAR EN YOUTUBE STUDIO (sistema diario desde 5 dic 2026)
Una ejecución por noche produce los 3 videos del día siguiente y los programa (9:00 a. m., 2:00 p. m. y 7:00 p. m. Bogotá; horario fijo pedido por Fido el 8 dic, 5 h entre videos).
Subida igual que siempre (DataTransfer al input file, título en (270,230), clic en "Detalles" (110,172) — NUNCA Escape —, descripción en (270,390), "No es para niños", 3× #next-button). En Visibilidad:
1. Clic (270,452) para desplegar "Programar" (la fecha por defecto es mañana; verificar).
2. Clic en la zona horaria (365,387) y por JS clic en el `tp-yt-paper-item` cuyo texto coincide con /Bogot/ (<40 caracteres).
3. Por JS: focus()+select() en `ytcp-visibility-scheduler input`; luego escribir con la herramienta computer "9:00 a.m." / "2:00 p.m." / "7:00 p.m." y Return.
4. Verificar el texto de `ytcp-visibility-scheduler`: "<fecha> | (GMT-05:00) Bogotá | … || <hora>".
5. Clic #done-button (dice "Programar") y leer el enlace de `a[href*=shorts/]`.
Si el PC no estuvo disponible en la ejecución nocturna, en la siguiente ejecución hacer también los del día actual que falten (los turnos ya pasados se publican de inmediato).

## ESTILO "HISTORIA ¿POR QUÉ?" (pedido de Fido, 6 dic 2026 — formato PREFERIDO)
Referencias que le gustan: TikToks de @dateunshoort ("¿Por qué tienes alergias?") y @momentumviralmx (Voyager 1). Son historias que explican un porqué, no listas.
- Gancho = una pregunta o afirmación que abre un misterio ("¿Por qué el mar es salado y los ríos no?", "Los flamencos nacen grises").
- La explicación va paso a paso como una cadena de causas (A → B → C), con 7–8 frases cortas y una escena distinta por frase (cambia cada 2–4 s).
- Cierre con un giro o dato que sorprenda, y luego el CTA. Duración de 30–45 s.
- Temas variados: animales, cuerpo, espacio, Tierra/océanos, historia, tecnología, comida. Que la cadena causal esté verificada en fuentes fiables.
- Al menos 1 de los 3 videos diarios (idealmente 2) en este estilo; el resto rota con los demás formatos.

## SUBIDA ROBUSTA (si cambian las coordenadas del navegador)
Título y descripción por JS (no dependen de clics): en el diálogo, `tb = q(document,'#textbox').filter(e=>e.offsetParent)`; para cada uno: `el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, texto)`.
Programar por JS: clic en `#second-container-expand-button`; en `ytcp-visibility-scheduler` clic al botón cuyo texto es "Zona horaria" y luego al `tp-yt-paper-item` /Bogot/; foco+select al input de la hora; escribir la hora con la herramienta computer + Return; verificar el texto y clic en `#done-button`.
