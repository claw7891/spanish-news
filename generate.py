#!/usr/bin/env python3
"""Generate Spanish news site with audio files."""

import os
from gtts import gTTS

BASE_DIR = "/home/openclaw/.openclaw/workspace/spanish-news"
AUDIO_DIR = os.path.join(BASE_DIR, "audio")
os.makedirs(AUDIO_DIR, exist_ok=True)

# ── Story texts (Level 2 Spanish, ~250 words each) ──────────────

stories = []

# Story 1: Incendios forestales
stories.append({
    "title": "España refuerza la lucha contra incendios forestales",
    "source": "La Moncloa / El Mundo",
    "date": "21 de mayo de 2026",
    "text": (
        "El presidente del Gobierno, Pedro Sánchez, ha presentado la mayor campaña "
        "contra incendios forestales de la historia de España. La presentación tuvo lugar "
        "en la Base Aérea de Torrejón de Ardoz, en Madrid. Después de los terribles "
        "incendios del verano de 2025, que fueron los peores de la historia reciente, "
        "el Gobierno ha decidido prepararse mucho mejor. Sánchez dijo que \"hemos puesto "
        "todos los medios al alcance del Estado\" para que algo así no vuelva a ocurrir.\n\n"
        "Este año, España contará con 15 aviones anfibios, nuevos helicópteros Chinook "
        "y Cougar, y aviones A400M con sistemas especiales para apagar incendios. "
        "También habrá drones de alta capacidad, cámaras térmicas, vehículos todoterreno "
        "y sistemas avanzados de vigilancia. El Gobierno ha prometido añadir 7 nuevos "
        "aviones DHC-515 en los próximos años, dentro del Plan Industrial de Defensa.\n\n"
        "Sánchez también destacó la importancia de la coordinación entre las diferentes "
        "administraciones: el Gobierno central, las comunidades autónomas y los ayuntamientos. "
        "Además, el Gobierno ha firmado un nuevo convenio laboral para las brigadas "
        "forestales, conocidas como BRIF, con mejores salarios y condiciones de trabajo "
        "para los bomberos forestales.\n\n"
        "El presidente pidió un \"gran pacto nacional\" contra los incendios. \"Frente al "
        "fuego, no hay ideologías\", dijo. Recordó que el cambio climático hace que los "
        "incendios sean más peligrosos cada año. Por eso, la concienciación ciudadana "
        "es fundamental para prevenir el fuego este verano."
    ),
})

# Story 2: Carreras ilegales
stories.append({
    "title": "Once detenidos por organizar carreras ilegales de coches",
    "source": "EFE / La Vanguardia",
    "date": "24 de mayo de 2026",
    "text": (
        "La Guardia Civil ha detenido a once personas por organizar carreras ilegales "
        "de coches modificados en varias zonas de España. Las carreras se celebraban "
        "principalmente en polígonos industriales del sur de Madrid, y también en Toledo, "
        "Cuenca y Navarra. Las quedadas llegaban a reunir a más de 500 personas, "
        "que se concentraban para ver los coches y las carreras.\n\n"
        "Los detenidos usaban aplicaciones de mensajería como WhatsApp y Telegram "
        "para avisar a los participantes de los lugares y las horas de las carreras. "
        "Así intentaban evitar ser descubiertos por la policía. Las carreras se hacían "
        "con coches modificados para alcanzar velocidades muy altas en vías públicas. "
        "Esto ponía en peligro tanto a los participantes como a los ciudadanos que "
        "vivían o trabajaban cerca de los polígonos.\n\n"
        "Durante la operación, la Guardia Civil intervino varios vehículos, teléfonos "
        "móviles y documentos relacionados con la organización de las carreras. Los "
        "agentes investigan a los detenidos por delitos contra la seguridad vial y por "
        "pertenencia a un grupo criminal organizado. Algunos de los detenidos ya tenían "
        "antecedentes por delitos similares.\n\n"
        "Las autoridades recuerdan que este tipo de carreras son muy peligrosas. En los "
        "últimos años ha habido accidentes graves, algunos con víctimas mortales. "
        "La Guardia Civil ha anunciado que seguirá vigilando para evitar que se repitan "
        "estas actividades ilegales en carreteras y polígonos industriales."
    ),
})

# Story 3: Ley de Calidad Ambiental
stories.append({
    "title": "Castilla-La Mancha ultima una nueva Ley de Calidad Ambiental",
    "source": "La Razón / infoCLM",
    "date": "24 de mayo de 2026",
    "text": (
        "El Gobierno de Castilla-La Mancha está ultimando una nueva Ley de Calidad "
        "Ambiental para la región. La ley, que se prevé aprobar a finales de 2026, "
        "creará un marco normativo propio alineado con la legislación nacional y "
        "europea. La consejera de Desarrollo Sostenible, Esther Villarrubia, ha "
        "presentado los detalles principales de la nueva normativa.\n\n"
        "La ley tiene varios objetivos importantes. El primero es simplificar los "
        "trámites administrativos para hacer más fácil la actividad económica en la "
        "región. Al mismo tiempo, la normativa aplicará los estándares medioambientales "
        "más exigentes a la hora de evaluar nuevos proyectos. Esto significa que las "
        "empresas podrán obtener permisos ambientales de forma más rápida, pero siempre "
        "respetando el medio ambiente.\n\n"
        "Villarrubia ha explicado que la nueva ley también mejorará la protección del "
        "aire, el agua y el suelo en Castilla-La Mancha. La región quiere ser un "
        "ejemplo en protección ambiental dentro de España. La ley sigue las directrices "
        "de la Unión Europea y refuerza el compromiso de la comunidad autónoma con la "
        "sostenibilidad.\n\n"
        "La consejera ha destacado que la ley está en su fase final de elaboración. "
        "Se espera que esté lista para finales de este año. Con esta normativa, "
        "Castilla-La Mancha tendrá un marco jurídico moderno que equilibra el desarrollo "
        "económico con la protección del medio ambiente para mejorar la calidad de vida "
        "de todos los ciudadanos."
    ),
})

# ── Generate audio files ──────────────────────────────────────────

print("Generating audio files...")

for i, story in enumerate(stories, 1):
    text = story["text"]
    
    # Normal speed
    normal_path = os.path.join(AUDIO_DIR, f"story{i}_normal.mp3")
    tts_normal = gTTS(text=text, lang="es", slow=False)
    tts_normal.save(normal_path)
    print(f"  ✓ Story {i} normal: {normal_path}")
    
    # Slow speed
    slow_path = os.path.join(AUDIO_DIR, f"story{i}_slow.mp3")
    tts_slow = gTTS(text=text, lang="es", slow=True)
    tts_slow.save(slow_path)
    print(f"  ✓ Story {i} slow: {slow_path}")

# ── Generate HTML ────────────────────────────────────────────────

print("\nGenerating HTML...")

def esc(text):
    """Escape text for HTML."""
    return (text
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#39;"))

def format_text(text):
    """Convert newlines to <p> tags."""
    paragraphs = text.strip().split("\n\n")
    return "".join(f"<p>{esc(p.strip())}</p>\n" for p in paragraphs if p.strip())

html_parts = []

# Helper functions for HTML generation
def story_html(idx, story):
    normal_mp3 = f"audio/story{idx}_normal.mp3"
    slow_mp3 = f"audio/story{idx}_slow.mp3"
    body = format_text(story["text"])
    
    return f"""
    <article class="story" id="story{idx}">
      <div class="story-header">
        <span class="story-number">Historia {idx}</span>
        <span class="story-date">{esc(story["date"])}</span>
      </div>
      <h2>{esc(story["title"])}</h2>
      <p class="source">Fuente: {esc(story["source"])}</p>
      <div class="story-text">
        {body}
      </div>
      <div class="audio-section">
        <h3>🎧 Escuchar esta noticia</h3>
        <div class="audio-controls">
          <div class="audio-player">
            <span class="speed-label">🔊 Velocidad normal</span>
            <audio controls preload="metadata">
              <source src="{normal_mp3}" type="audio/mpeg">
              Tu navegador no soporta el elemento de audio.
            </audio>
          </div>
          <div class="audio-player">
            <span class="speed-label">🐢 Velocidad lenta</span>
            <audio controls preload="metadata">
              <source src="{slow_mp3}" type="audio/mpeg">
              Tu navegador no soporta el elemento de audio.
            </audio>
          </div>
        </div>
      </div>
    </article>
    """

for i, story in enumerate(stories, 1):
    html_parts.append(story_html(i, story))

stories_html = "\n".join(html_parts)

html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Noticias en Español</title>
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    
    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: #0f0f0f;
      color: #e0e0e0;
      line-height: 1.7;
      padding: 0;
    }}
    
    .container {{
      max-width: 800px;
      margin: 0 auto;
      padding: 20px;
    }}
    
    header {{
      text-align: center;
      padding: 40px 0 30px;
      border-bottom: 1px solid #2a2a2a;
      margin-bottom: 30px;
    }}
    
    header h1 {{
      font-size: 2.2rem;
      font-weight: 700;
      color: #fff;
      margin-bottom: 8px;
    }}
    
    header p {{
      color: #999;
      font-size: 0.95rem;
    }}
    
    .story {{
      background: #1a1a1a;
      border-radius: 12px;
      padding: 30px;
      margin-bottom: 30px;
      border: 1px solid #2a2a2a;
    }}
    
    .story-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
      font-size: 0.85rem;
    }}
    
    .story-number {{
      background: #2563eb;
      color: #fff;
      padding: 3px 10px;
      border-radius: 20px;
      font-weight: 600;
      font-size: 0.8rem;
    }}
    
    .story-date {{
      color: #777;
    }}
    
    .story h2 {{
      font-size: 1.4rem;
      font-weight: 700;
      color: #fff;
      margin-bottom: 6px;
      line-height: 1.3;
    }}
    
    .source {{
      color: #60a5fa;
      font-size: 0.85rem;
      margin-bottom: 16px;
    }}
    
    .story-text p {{
      margin-bottom: 14px;
      color: #ccc;
    }}
    
    .audio-section {{
      margin-top: 24px;
      padding-top: 20px;
      border-top: 1px solid #2a2a2a;
    }}
    
    .audio-section h3 {{
      font-size: 1rem;
      color: #aaa;
      margin-bottom: 14px;
    }}
    
    .audio-controls {{
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    
    .audio-player {{
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }}
    
    .speed-label {{
      min-width: 150px;
      font-size: 0.9rem;
      color: #999;
    }}
    
    audio {{
      flex: 1;
      min-width: 200px;
      height: 40px;
    }}
    
    footer {{
      text-align: center;
      padding: 30px;
      color: #555;
      font-size: 0.85rem;
    }}
    
    @media (max-width: 600px) {{
      .container {{ padding: 10px; }}
      header h1 {{ font-size: 1.6rem; }}
      .story {{ padding: 20px; }}
      .story h2 {{ font-size: 1.2rem; }}
      .audio-player {{ flex-direction: column; align-items: flex-start; }}
      .speed-label {{ min-width: auto; }}
      audio {{ width: 100%; }}
    }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>📰 Noticias en Español</h1>
      <p>Resúmenes de noticias actuales en español nivel 2</p>
    </header>
    
    <main>
      {stories_html}
    </main>
    
    <footer>
      <p>Noticias en Español — Nivel 2 (Intermedio)</p>
      <p>Fechas: 21-24 de mayo de 2026</p>
    </footer>
  </div>
</body>
</html>"""

html_path = os.path.join(BASE_DIR, "index.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

print(f"  ✓ HTML: {html_path}")
print("\nDone! All files generated.")
