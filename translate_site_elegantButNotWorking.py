import os
import sys
import json
import urllib.request

# Pull the API key from your environment configuration 
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
  print("Error: GEMINI_API_KEY environment variable is missing.")
  sys.exit(1)

def call_gemini_api(system_instruction, user_text, temperature=0.1):
  # Using the official native Gemini 2.5 API route which handles raw requests perfectly
  url = f"https://googleapis.com{api_key}"
  
  headers = {
    "Content-Type": "application/json"
  }
  
  # Format payload exactly according to Google Gemini native API specifications
  payload = {
    "contents": [{
      "parts": [{"text": user_text}]
    }],
    "systemInstruction": {
      "parts": [{"text": system_instruction}]
    },
    "generationConfig": {
      "temperature": temperature
    }
  }
  
  try:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req) as response:
      res_body = json.loads(response.read().decode("utf-8"))
      # Navigate the official Gemini JSON structure to extract text output
      return res_body["candidates"][0]["content"]["parts"][0]["text"].strip()
  except Exception as e:
    print(f"API Connection Error: {e}")
    return user_text

def translate_html_file(input_path, output_path):
  if not os.path.exists(input_path):
    print(f"Skipping HTML: {input_path} not found.")
    return
  print(f"Processing HTML: {input_path} -> {output_path}")
  with open(input_path, 'r', encoding='utf-8') as f:
    html_content = f.read()
  system_instruction = (
    "You are an expert localization engineer. Translate all German user interface text labels, headers, "
    "and button values in this HTML code into clean English. "
    "CRITICAL STRUCTURAL SECURITY:\n"
    "1. Do not alter, delete, or break any HTML tags, structural layout, tag parameters, IDs, classes, or script imports.\n"
    "2. Only change the natural German text found outside of tags or within attribute strings like placeholder or title.\n"
    "3. Change the root language attribute to english (<html lang=\"en\").\n"
    "4. Return the complete, updated HTML script code. Do not include markdown code block syntax or explanations."
  )
  translated_html = call_gemini_api(system_instruction, html_content, temperature=0.0)
  for marker in ["```html", "```xml", "```"]:
    if translated_html.startswith(marker):
      translated_html = translated_html.split(marker, 1).rsplit("```", 1).strip()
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
  system_instruction = (
    "You are an expert JavaScript developer and localization engineer. "
    "Translate all German UI strings, canvas element labels, text literals, and descriptive terms inside this JavaScript file into English.\n"
    "CRITICAL SYNTAX SECURITY PROTOCOLS:\n"
    "1. DO NOT touch or rename any system variable declarations, formulas, object keys, conditional equations, or execution loops.\n"
    "2. ONLY convert natural German phrases bounded within string literals (e.g. text for ctx.fillText, alerts, or arrays of values).\n"
    "3. Output the absolute FULL rewritten javascript text code. Do not include markdown code block fences (```js) or notes. Start directly with the code lines."
  )
  translated_js = call_gemini_api(system_instruction, js_code, temperature=0.0)
  for marker in ["```javascript", "```js", "```"]:
    if translated_js.startswith(marker):
      translated_js = translated_js.split(marker, 1).rsplit("```", 1).strip()
  with open(output_path, 'w', encoding='utf-8') as f:
    f.write(translated_js)
  print(f"Saved JS to: {output_path}")

if __name__ == "__main__":
  translate_html_file('index.html', 'index_en.html')
  translate_js_file('js/simulation.js', 'js/simulation_en.js')
