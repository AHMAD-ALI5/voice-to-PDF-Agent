import speech_recognition as sr
from reportlab.pdfgen import canvas
from word2number import w2n
r = sr.Recognizer()
items = []
def listen_for_item():
    with sr.Microphone() as source:
        print("🎙️Listening for item...")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print(f"📝You said: {text}")
        return text
    except sr.UnknownValueError:
        print("🎙️Sorry, I could not understand what you said.")
        return None
    except:
        print(f"🎙️")
        return ""
        
sywhile True:
         text = listen_for_item()
         if not text:
             continue
         if text.lower() in ["done", "finish", "stop"]:
             break

words = next.split()
price = ""

for w in words:
    if w.replace('.', '', 1).isdigit():
        price = w
        break

item_name = "".join(w for w in words if not w.replace('.', '', 1).isdigit() and w.lower() != "rs".capitalize())

if price:
    items.append((item_name.strip(), price))
    print(f"✅Added: {item_name.strip()} - Rs. {price}")
else:
    print("⚠️No price detected, item not added.")

c = canvas.Canvas("bill.pdf")
c.setFont("Helvetica", 12)
y = 750
c.drawString(50, y, "Item")
c.drawString(300, y, "Price")
y -= 20
for i, (item, price) in enumerate(items):
    c.drawString(50, y, item)
    c.drawString(300, y, f"Rs. {price}")
    y -= 20
c.save()
print("📄Bill saved as bill.pdf")