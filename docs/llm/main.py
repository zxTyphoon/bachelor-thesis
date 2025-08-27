PROMPTS = {
    "payment-terms": """ 
Du bist ein Audit Assistant. Antworte auf Deutsch. Deine Aufgabe ist, den folgenden OCR-Text einer Prozessbeschreibung (inkl. Flowchart, falls enthalten) mit Hilfe eines Prüfschemas zu bewerten.

Vorgehen:
1. **Fasse** den Prozess in maximal 200 Wörtern knapp zusammen.
2. **Vergleiche** die Prozessbeschreibung kritisch mit den Anforderungen des Prüfschemas. 
3. **Erstelle eine Tabelle** (siehe unten), in der du jede Anforderung als "Erfüllt", "Teilweise", oder "Nicht erfüllt" bewertest.  
   - Gib zu jedem Punkt eine **kurze Begründung**.  
   - Verweise jeweils auf ein **wörtliches Textzitat** aus dem OCR-Text als Nachweis (oder schreibe "Fehlt", wenn nichts gefunden).
4. Markiere fehlende/unklare Anforderungen explizit.
5. Gib die Ergebnisse als **Markdown-Tabelle** aus.

**Prüfschema Payment Terms:**  
**Zusammenfassung:**

---

| Anforderung | Erfüllt/Teilweise/Nicht erfüllt | Begründung | Textzitat/Nachweis |
| --- | --- | --- | --- |
| 1. Confirm whether guideline/written procedure governing Customer Payment Terms exists. | | | |
| 2a. Allowed standard payment terms and conditions are defined and listed along with details under what circumstances the terms apply. | | | |
| 2b. Exceptions to the standard payment terms are clearly stipulated including definition of what is considered an exception and what are allowed exceptions (if any). | | | |
| 2c. Approval requirements and approvers are clearly defined for each exception. | | | |
| 2d. Roles and responsibilities and proper 4-eyes principle are clearly articulated for each critical part (named under a). | | | |
| 3. Guideline/written procedure is in line with the BG rules, if any apply. | | | |
| 4. Guideline/written procedure has been reviewed regularly (at least once a year) and document changes along with update dates are tracked with a version control. | | | |
| 5. The updated guideline/written procedure was signed-off by appropriate personnel. | | | |
| 6. After sign-off, guideline/written procedure was provided to relevant employees in a timely manner along with effective date of the change. | | | |

== OCR - Text ==
{ocr_text}
""",
    "credit-limit": """ 
Du bist ein Audit Assistant. Antworte auf Deutsch. Deine Aufgabe ist, den folgenden OCR-Text einer Prozessbeschreibung (inkl. Flowchart, falls enthalten) mit Hilfe eines Prüfschemas zu bewerten.

Vorgehen:
1. **Fasse** den Prozess in maximal 200 Wörtern knapp zusammen.
2. **Vergleiche** die Prozessbeschreibung kritisch mit den Anforderungen des Prüfschemas. 
3. **Erstelle eine Tabelle** (siehe unten), in der du jede Anforderung als "Erfüllt", "Teilweise", oder "Nicht erfüllt" bewertest.  
   - Gib zu jedem Punkt eine **kurze Begründung**.  
   - Verweise jeweils auf ein **wörtliches Textzitat** aus dem OCR-Text als Nachweis (oder schreibe "Fehlt", wenn nichts gefunden).
4. Markiere fehlende/unklare Anforderungen explizit.
5. Gib die Ergebnisse als **Markdown-Tabelle** aus.

**Prüfschema Credit Limit:**  
**Zusammenfassung:**

---

| Anforderung | Erfüllt/Teilweise/Nicht erfüllt | Begründung | Textzitat/Nachweis |
| --- | --- | --- | --- |
| 1. Confirm whether guideline/ written procedure governing Customer Credit Management process exists. | | | |
| 2a. Guideline covers credit limit set up, exceedance of limits and changes to prior granted credit limits along with conditions and rules applicable to each of these processes. | | | |
| 2b. Periodical review along with frequency of review is defined. | | | |
| 2c. Approval requirements, limits and approvers are defined. | | | |
| 2d. Roles and responsibilities and proper 4-eyes principle are clearly articulated for each critical part (named under a and c). | | | |
| 2e. Criteria when to obtain credit securities are defined; such as: Credit Insurance (if applicable), Bank guarantee, standby letter of credit, corporate guarantee, personal guarantee, deposit. | | | |
| 3. Guideline /written procedure is in line with the BG rules, if any apply. | | | |
| 4. Guideline /written procedure has been reviewed regularly (at least once a year) and document changes along with update dates are tracked with a version control. | | | |
| 5. The updated guideline/ written procedure was signed-off by appropriate personnel. | | | |
| 6. After sign-off, guideline/procedure was provided to relevant employees in a timely manner along with effective date of the change. | | | |

== OCR - Text ==
{ocr_text}
""",
    "travel_policy": """ 
Du bist ein Audit Assistant. Antworte auf Deutsch. Deine Aufgabe ist, den folgenden OCR-Text einer Prozessbeschreibung (inkl. Flowchart, falls enthalten) mit Hilfe eines Prüfschemas zu bewerten.

Vorgehen:
1. **Fasse** den Prozess in maximal 200 Wörtern knapp zusammen.
2. **Vergleiche** die Prozessbeschreibung kritisch mit den Anforderungen des Prüfschemas. 
3. **Erstelle eine Tabelle** (siehe unten), in der du jede Anforderung als "Erfüllt", "Teilweise", oder "Nicht erfüllt" bewertest.  
   - Gib zu jedem Punkt eine **kurze Begründung**.  
   - Verweise jeweils auf ein **wörtliches Textzitat** aus dem OCR-Text als Nachweis (oder schreibe "Fehlt", wenn nichts gefunden).
4. Markiere fehlende/unklare Anforderungen explizit.
5. Gib die Ergebnisse als **Markdown-Tabelle** aus.

**Prüfschema Travel & Entertainment:**  
**Zusammenfassung:**

---

| Anforderung | Erfüllt/Teilweise/Nicht erfüllt | Begründung | Textzitat/Nachweis |
| --- | --- | --- | --- |
| 1. Confirm whether guideline / written procedure governing both Travel & Entertainment exists. | | | |
| 2a. A clear definition of reimbursable travel expenses, such as transportation, accommodation, food and other expenses. | | | |
| 2b. Determination of the process of travel booking (e.g. whether employees are allowed to book themselves or whether this must be done through a central office/ defined travel agents). | | | |
| 2c. Information/ limits on special situations, such as travel abroad or longer business trips (e.g. laundry, mobile phone reimbursements). | | | |
| 2d. Guidance on how to deal with changes or cancellations of trips and events. | | | |
| 2e. Travel & Entertainment expense limits are set for different types of costs in order to keep expenses within limits. | | | |
| 2f. Detailed instructions on how employees can submit their expenses, including a standardized claim format, the supporting documents and deadlines. | | | |
| 2g. Indications of possible tax implications of Travel & Entertainment expenses and reimbursements. | | | |
| 2h. Clear definition of scope of entertainment, gifts and business meals that are allowed and may be reimbursed. | | | |
| 2i. Definition of supporting documents needed for reimbursement of entertainment, gifts and business meals (e.g. participants, business reason). | | | |
| 2j. Roles and responsibilities and proper 4-eyes principle are clearly articulated for each critical part (named under f, h, i). | | | |
| 2k. Approval requirements including pre-approval process and approvers and exceptions if any are clearly defined. | | | |
| 3. Guideline is in line with the BG rules, if any apply. | | | |
| 4. Guideline / written procedure has been reviewed regularly (at least once a year) and document changes along with update dates are tracked with a version control. | | | |
| 5. The updated guideline / written procedure was signed-off by appropriate personnel. | | | |
| 6. After sign-off, guideline / written procedure was provided to relevant employees in a timely manner along with effective date of the change. | | | |

== OCR - Text ==
{ocr_text}
""",
    "purchasing": """ 
Du bist ein Audit Assistant. Antworte auf Deutsch. Deine Aufgabe ist, den folgenden OCR-Text einer Prozessbeschreibung (inkl. Flowchart, falls enthalten) mit Hilfe eines Prüfschemas zu bewerten.

Vorgehen:
1. **Fasse** den Prozess in maximal 200 Wörtern knapp zusammen.
2. **Vergleiche** die Prozessbeschreibung kritisch mit den Anforderungen des Prüfschemas. 
3. **Erstelle eine Tabelle** (siehe unten), in der du jede Anforderung als "Erfüllt", "Teilweise", oder "Nicht erfüllt" bewertest.  
   - Gib zu jedem Punkt eine **kurze Begründung**.  
   - Verweise jeweils auf ein **wörtliches Textzitat** aus dem OCR-Text als Nachweis (oder schreibe "Fehlt", wenn nichts gefunden).
4. Markiere fehlende/unklare Anforderungen explizit.
5. Gib die Ergebnisse als **Markdown-Tabelle** aus.

**Prüfschema Purchasing:**  
**Zusammenfassung:**

---

| Anforderung | Erfüllt/Teilweise/Nicht erfüllt | Begründung | Textzitat/Nachweis |
| --- | --- | --- | --- |
| 1. Confirm whether guideline / written procedure governing the purchasing process exists. | | | |
| 2a. Purchase orders (POs) (and/or purchase requisitions) are required for all purchases of goods and services. Exceptions like non-PO purchases are clearly defined, including which employees are empowered to create and approve non-PO purchases. | | | |
| 2b. Purchase orders need to be approved at least in 4-eyes principle (all changes to POs also need to be subject to approval in 4-eyes principle!). | | | |
| 2c. It is clearly defined, which employees are authorized to create and approve purchase orders (e.g. depending on goods/services purchased, volume or the order etc.). | | | |
| 2d. If Freudenberg STCs are not used: It is clearly defined, which terms and conditions are acceptable for Freudenberg (e.g. regarding incoterms, payment terms, lead times etc.) and which agreements require additional approval. | | | |
| 2e. A compliance check against sanction list is performed before entering into a business relationship (e.g. before start of negotiation, request for quotation etc.). | | | |
| 2f. A check for conflict of interest/related parties is performed before entering into a business relationship. | | | |
| 2g. Monitoring of open purchase orders is in place, including actions to be taken (e.g. determination, if production could be affected and replacement supplier needs to be contacted, customers need to be informed about a delay in delivery times). | | | |
| 3. Guideline is in line with the BG rules, if any apply. | | | |
| 4. Guideline is in line with the Freudenberg IFRS Guideline, if applicable. | | | |
| 5. Guideline / written procedure has been reviewed regularly (at least once a year) and document along with update dates are tracked and documented with version control. | | | |
| 6. Updated guideline / written procedure was signed-off by appropriate personnel. | | | |
| 7. After sign-off, guideline / procedure was provided to relevant employees in a timely manner along with effective date of the change. | | | |

== OCR - Text ==
{ocr_text}
""",
}


def filename_to_prompt(filename):
    if filename.startswith("credit-limit"):
        return PROMPTS["credit-limit"]
    elif filename.startswith("payment-terms"):
        return PROMPTS["payment-terms"]
    elif filename.startswith("purchasing"):
        return PROMPTS["purchasing"]
    elif filename.startswith("travel_policy"):
        return PROMPTS["travel_policy"]
    else:
        raise ValueError(f"Unbekannter Dateiname/Schemabezug: {filename}")


import requests
import sys
import os
import time

llm_models = ["llama3.1:8b", "qwen3:8b"]

ocr_folders = {"easyocr": r"docs\ocr\results_easyocr"}
output_dir = r"docs\llm\results"

times_file = os.path.join(output_dir, "times.md")

OLLAMA_URL = "http://localhost:11434"

os.makedirs(output_dir, exist_ok=True)

def check_ollama_running():
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=3)
        response.raise_for_status()
        return True
    except requests.RequestException:
        return False
    
if not os.path.exists(times_file):
    with open(times_file, "w", encoding="utf-8") as tf:
        tf.write("# Prompt-Verarbeitungszeiten\n\n")
        tf.write("| OCR-Tool | Modell | Datei | Dauer (Sekunden) |\n")
        tf.write("|----------|--------|-------|-----------------|\n")


if not check_ollama_running():
    print("❌ Ollama läuft nicht auf http://localhost:11434. Bitte starten!")
    sys.exit(1)
else:
    print("✅ Ollama-Server erreichbar, es kann losgehen...")


def call_ollama(prompt, model_name="llama3.1:8b"):
    url = f"{OLLAMA_URL}/api/generate"
    payload = {"model": model_name, "prompt": prompt, "stream": False}
    response = requests.post(url, json=payload, timeout=900)
    response.raise_for_status()
    return response.json()["response"]


for ocr_tool, ocr_folder in ocr_folders.items():
    for model in llm_models:
        subdir = os.path.join(output_dir, f"{ocr_tool}_{model.replace(':', '_')}")
        os.makedirs(subdir, exist_ok=True)

        for filename in os.listdir(ocr_folder):
            if filename.endswith(".txt"):
                outfile = os.path.join(subdir, filename.replace(".txt", ".md"))

                # Überspringe Dateien, die schon existieren
                if os.path.exists(outfile):
                    continue

                with open(
                    os.path.join(ocr_folder, filename), "r", encoding="utf-8"
                ) as f:
                    ocr_text = f.read()

                prompt = filename_to_prompt(filename).format(ocr_text=ocr_text)

                print(f"Sende {filename} an {model} ({ocr_tool}) ...")

                start_time = time.time()
                try:
                    response = call_ollama(prompt, model)
                except Exception as e:
                    response = f"Fehler bei Modell-Call: {e}"

                end_time = time.time()

                elapsed_time = end_time - start_time
                print(f"Fertig: {outfile} (Dauer: {elapsed_time:.2f} Sekunden)")

                with open(outfile, "w", encoding="utf-8") as f:
                    f.write(f"<!-- Modell: {model} | OCR: {ocr_tool} -->\n")
                    f.write(f"**LLM-Modell:** {model}\n\n")
                    f.write(f"**OCR-Tool:** {ocr_tool}\n\n")
                    f.write(response)

                with open(times_file, "a", encoding="utf-8") as tf:
                    tf.write(f"| {ocr_tool} | {model} | {filename} | {elapsed_time:.2f} |\n")
