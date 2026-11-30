# Pipeline diario de Shorts (ES + EN)

Canales: ES @DatoCuriosoAlDia (Windsor youtube account 136856) · EN @CuriousFactADay (account 136853).

1. Setup: `pip install --break-system-packages kokoro-onnx soundfile` y descargar a `models/`:
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx -> models/kokoro.onnx
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin -> models/voices.bin
2. Escribir `out/spec.json` con: {"topic", "es":{"lines":[4 frases],"caps":[[chunks por frase]],"title","description","tags"}, "en":{...}}.
   Números escritos en palabras dentro de "lines" (para la voz) y en cifras dentro de "caps".
3. `python3 pipeline/tts.py out/spec.json`
4. Visuales: escribir un render para el tema tomando `render_venus_example.py` como plantilla
   (1080x1920, 30 fps, subtítulos grandes amarillos/blancos, 4 escenas, música original generada con numpy, sin imágenes de terceros).
5. Guardar en `videos/AAAA-MM-DD_<slug>_<lang>.mp4`, commit y push a main.
6. Subir con Windsor `upload_video` usando la URL raw:
   https://raw.githubusercontent.com/fidohr0822-hub/shorts-curiosidades/main/videos/<archivo>
   privacy_status=private, publish_at=18:00 hora Bogotá (-05:00), made_for_kids=false, category_id=27.
7. Registrar el tema en `historial.md` para no repetir.
