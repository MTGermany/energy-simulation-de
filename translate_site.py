import os
import sys

# Comprehensive dictionary mapping your exact energy-simulation.de German UI strings to English
# German Umlaute:
# \u00e4 = ä  |  \u00f6 = ö  |  \u00fc = ü  |  \u00df = ß
# &auml; = ä  |  \u00f6 = ö  |  \u00fc = ü  |  \u00df = ß
DICTIONARY = {
  "Energie-Simulation": "Energy Simulation",
  "Energie-Simulationen": "Energy Simulations",
  "Gehe zu Speicher-<br>attributen/Strategie": "Go to storage attributes/strategy",
  "Gehe zu Speicher-<br>\nattributen/Strategie": "Go to storage attributes/strategy",
  "Gehe zu Speicher- attributen/Strategie": "Go to storage attributes/strategy",
  "Gehe zur Speicheransicht": "Go to storage view",
  "Gehe zu Angebot/Nachfrage": "Go to supply/demand view",
  "Nachfrage": "Demand",
  "Allgemein": "General",
  "W&auml;rmepumpen": "Heat pumps",
  "Kraftwerkspark": "Power plant fleet",
  "konstant wie bisher": "constant as before",
  "Wind onshore": "Wind onshore",
  "Wind offshore": "Wind offshore",
  "Kernkraft": "Nuclear power",
  "Kohle": "Coal",
  "Gas": "Gas",
  "Batterien": "Batteries",
  "Lade-/Entladeleistung": "Charging/Discharging power",
  "Ladeleistung": "Charging power",
  "Laufwasser": "Hydro",
  "Entladeleistung": "Discharging power",
  "Kapazit\u00e4t": "Capacity",
  "Kapazit&auml;t": "Capacity",
  "Wasserstoff": "Hydrogen",
  "Maximale Import- und Exportleistung": "Maximum import and export capacity",
  "allle Nachbarn": "all neighbors",
  "Strategie": "Strategy",
  "Aktuelle Strategie": "Current strategy",
  "Klimaschoner": "Climate saver",
  "Safety first": "Safety first",
  "Gr\u00fcn": "Green",
  "Gr&uuml;n": "Green",
  "Pumpspeicher": "Pumped hydro",
  "Wasserkraft": "Hydropower",
  "H2-Speicher": "H2 storage",
  "Biomasse": "Biomass"
}

def translate_content(content):
  """
  Replaces German terms with English variants using an exact substring swap.
  Keys are sorted by length descending so longer phrases are processed first.
  """
  updated = content
  for de_term in sorted(DICTIONARY.keys(), key=len, reverse=True):
    en_term = DICTIONARY[de_term]
    updated = updated.replace(de_term, en_term)
  return updated

def translate_html_file(input_path, output_path):
  if not os.path.exists(input_path):
    print(f"Skipping HTML: {input_path} not found.")
    return
  print(f"Processing HTML: {input_path} -> {output_path}")
  
  with open(input_path, 'r', encoding='utf-8') as f:
    html_content = f.read()
    
  # 1. Update root language attribute configuration
  html_content = html_content.replace('lang="de"', 'lang="en"').replace("lang='de'", "lang='en'")
  
  # 2. Automatically link the new English asset code files inside index_en.html
  html_content = html_content.replace('src="js/graphics.js"', 'src="js/graphics_en.js"')
  html_content = html_content.replace('src="js/gui.js"', 'src="js/gui_en.js"')
  html_content = html_content.replace("src='js/graphics.js'", "src='js/graphics_en.js'")
  html_content = html_content.replace("src='js/gui.js'", "src='js/gui_en.js'")
  
  # 3. Perform explicit string replacements
  translated_html = translate_content(html_content)
  
  with open(output_path, 'w', encoding='utf-8') as f:
    f.write(translated_html)
  print(f"Saved HTML to: {output_path}")

def translate_js_file(input_path, output_path):
  if not os.path.exists(input_path):
    print(f"Skipping JavaScript: {input_path} not found.")
    return
  print(f"Processing JavaScript: {input_path} -> {output_path}")
  
  with open(input_path, 'r', encoding='utf-8') as f:
    js_code = f.read()
    
  translated_js = translate_content(js_code)
  
  with open(output_path, 'w', encoding='utf-8') as f:
    f.write(translated_js)
  print(f"Saved JS to: {output_path}")

if __name__ == "__main__":
  # Execute pipeline tasks for the correct GUI / Graphics file architecture
  translate_html_file('index.html', 'index_en.html')
  translate_js_file('js/graphics.js', 'js/graphics_en.js')
  translate_js_file('js/gui.js', 'js/gui_en.js')
