# Estilo 2 (animación propia)
Pasos desde `pipeline/estilo2`, con `python3 -m http.server 8765` corriendo en `pipeline/`:
1. Voz: `python3 pipeline/tts.py pipeline/estilo2/<x>_voz.json` (desde la raíz) y `palabras.py` para los tiempos por palabra.
2. Imagen: `node render.js <x>.js ../../out/words_<x>.json ../../out/full` · revisar antes con `hoja.sh`.
3. Sonido: `<x>_sonido.py` (usa `sfx.py`) y unir con ffmpeg.
Reglas: una idea por escena, dibujar lo que dice la voz, etiqueta con la palabra clave, datos verificados.
## Textos para YouTube
- colibri: "Este CORAZÓN late 1.200 veces por MINUTO 🐦❤️ (y cada noche se apaga) #shorts"
- bano: "¿Qué le pasa a tu CUERPO si NO te bañas en un MES? 🚿😬 #shorts" (aclarar en la descripción que los días son aproximados)
- cuervo: "Si MOLESTAS a un CUERVO, NO olvida tu CARA 🐦‍⬛😳 #shorts" (fuentes: Audubon, National Wildlife Federation, NPR)
`personas.js` tiene el personaje compartido (`guy`, `pill`); si cambia, revisar baño y cuervo.
- voyager: "Si le dices HOLA a esta NAVE, te contesta en 2 DÍAS 🛰️😳 #shorts" (fuentes: NASA Science, NASA JPL, CBS News)
- ojo: "Tienes un HUECO en la VISTA y NO lo sabes 👁️😳 (haz la prueba) #shorts" (fuentes: Eye/Nature 2024, York University, PBS). La voz lleva pausas extra tras las frases 4 (+1,5 s) y 5 (+1,2 s) para hacer la prueba.
- gato: "Tu GATO no le MAÚLLA a otros gatos: te MAÚLLA a TI 🐱😳 #shorts" (fuentes: The Conversation, National Geographic, Univ. de Sussex, Scientific Reports 2020). `gat()` en gato.js es un gato reutilizable; `guy` acepta `lid` (0 a 1) para cerrar los ojos.
- `vuelta.js`: 31 dic 2026, «Este año VIAJASTE 940 MILLONES de km y NI te enteraste 🌍😳 #shorts» (sol, avión, galaxia, calendario, cabina, celular, confeti)
- `bostezo.js`: 1 ene 2027, «RETO: NO BOSTECES viendo este video 🥱😳 #shorts» (fuentes: NPR/Provine, Univ. de Nottingham 2017, PubMed 3120687, PLoS ONE 2012 fetos, National Geographic perros). `guy` acepta `yawn` (0 a 1); `dog()` en bostezo.js es un perro reutilizable.
- `mosquito.js`: 2 ene 2027, «Por esto los MOSQUITOS te PICAN a TI y NO a tu amigo 🦟😳 #shorts» (fuentes: NIH y Rockefeller/Cell 2022, CDC, Univ. de Washington 2022, J. of Medical Entomology 2003). El ventilador funciona sobre todo porque diluye el olor, no porque vuelen mal. `mos()` es un mosquito reutilizable.
- `gps.js`: 3 ene 2027, «Sin EINSTEIN, el MAPA de tu celular NO serviría 📍😳 #shorts» (fuentes: Ohio State/Pogge, Penn State GEOG 862, Physics Today/Ashby, GPS.gov, NOAA, MIT). Reutilizables: `ein()` Einstein, `sat()` satélite, `mapa()`, `pin()`, `phone()`.
