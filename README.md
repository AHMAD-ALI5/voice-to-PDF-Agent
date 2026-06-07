Voice-Controlled Bill Generator 🎙️🛒📄
An interactive Python script that listens to spoken items and their prices, compiles them into a structured shopping/billing list, and dynamically exports the results into a clean PDF invoice (bill.pdf).

🚀 Features
Speech Recognition: Converts spoken item descriptions and numbers into digital text using the Google Speech Recognition API.

Smart Parsing: Automatically separates item names from their numerical prices (e.g., saying "Milk 150" extracts Milk as the item and 150 as the price).

PDF Billing Generation: Uses the reportlab canvas to build a neatly tabularized PDF receipt right in your project folder.

Interactive Loop: Continues to listen and append items until you explicitly say "done", "finish", or "stop".

🛠️ Prerequisites & Installation
To run this tool locally, you need Python installed alongside a few external libraries for voice synthesis and PDF formatting.

1. Install System Audio Dependencies
Because this project utilizes microphone interaction, some operating systems require basic sound development libraries:

macOS: brew install portaudio

Linux (Ubuntu/Debian): sudo apt-get install python3-pyaudio portaudio19-dev

Windows: No external system dependencies required.

2. Install Python Libraries
Install all required libraries via pip:

Bash
pip install speechrecognition reportlab word2number pyaudio
3. Clone this Repository
Bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
cd YOUR_REPOSITORY_NAME
💻 How To Run
Execute the program directly from your terminal:

Bash
python main.py
Flow of Execution:
The script will prompt you with 🎙️Listening for item....

Speak clearly into your microphone stating the item name and its price (e.g., "Chocolate cake 450" or "Biscuits 40").

The script will validate, extract, and print a confirmation message: ✅Added: Chocolate cake - Rs. 450.

When you are finished compiling your list, say "done", "finish", or "stop".

The application wraps up execution and outputs a bill.pdf document.

📦 Python Script (main.py)
Here is the clean, patched structure of the script included in this repository:

Python
import speech_recognition as sr
from reportlab.pdfgen import canvas
from word2number import w2n

r = sr.Recognizer()
items = []

def listen_for_item():
    with sr.Microphone() as source:
        print("🎙️ Listening for item...")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print(f"📝 You said: {text}")
        return text
    except sr.UnknownValueError:
        print("🎙️ Sorry, I could not understand what you said.")
        return None
    except Exception as e:
        print(f"🎙️ Error: {e}")
        return ""
        
# --- Main Logic Loop ---
while True:
    text = listen_for_item()
    if not text:
        continue
    if text.lower().strip() in ["done", "finish", "stop"]:
        break

    words = text.split()
    price = ""

    # Pull numerical values out of words
    for w in words:
        if w.replace('.', '', 1).isdigit():
            price = w
            break

    # Construct item name omitting digits and currency labels
    item_name = " ".join(
        w for w in words 
        if not w.replace('.', '', 1).isdigit() and w.lower() not in ["rs", "rupees"]
    )

    if price:
        items.append((item_name.strip(), price))
        print(f"✅ Added: {item_name.strip()} - Rs. {price}")
    else:
        print("⚠️ No price detected, item not added.")

# --- PDF Creation Stage ---
if items:
    c = canvas.Canvas("bill.pdf")
    c.setFont("Helvetica", 12)
    y = 750
    
    # Headers
    c.drawString(50, y, "Item")
    c.drawString(300, y, "Price")
    y -= 20
    
    # Populate PDF Rows
    for item, price in items:
        c.drawString(50, y, item if item else "Unnamed Item")
        c.drawString(300, y, f"Rs. {price}")
        y -= 20
        
    c.save()
    print("📄 Bill saved as bill.pdf")
else:
    print("🛒 No items to print. PDF creation skipped.")
🛠️ To-Do / Planned Upgrades
[ ] Add word-to-number parsing (word2number) handling so phrases like "Fifty Five" convert to raw digits natively.

[ ] Implement mathematical summing functionality to calculate and print an automated "Total Price" row at the bottom of the bill.

[ ] Add UI layouts or multi-page support for long lists preventing text spill over margins.

📄 License
This project is open source and available under the MIT License.
