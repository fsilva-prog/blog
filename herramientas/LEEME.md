# Herramientas de contenido

Scripts usados para producir el contenido de redes de Felipe Silva. No forman parte del sitio.

- carruseles.py, ley21850.py: definiciones de láminas de carruseles (dict L).
- render.py: genera out/NOMBRE-i.png con Playwright (`python3 render.py nombre1 nombre2`). Requiere `npm install` con package.json (fuentes y dependencias).
- story.py, story_guia.py, historias_destacadas.py: historias 1080x1920.
- carta.py: genera el modelo de carta de condonación (python-docx) que está en public/descargas.
- edit.py: edición de video vertical HLG (iPhone) con recorte, tonemap a SDR y subtítulos ASS desde el guion: `python3 edit.py ORIGEN SALIDA "silencios" guion.txt`, donde "silencios" son los pares inicio/fin de silencedetect -32dB d=0.22 (anteponer "0 0" si el habla parte al inicio).
- edit_sdr.py: igual, para videos SDR (sin tonemap).
