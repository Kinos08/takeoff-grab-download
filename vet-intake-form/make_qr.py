#!/usr/bin/env python3
"""
Generate a QR code (and a printable "scan me" sign) for the intake form.

Usage:
    python3 make_qr.py https://your-link-to-the-form

Needs:  pip install qrcode pillow
Outputs: intake-form-qr.png  (plain QR code)
         intake-form-sign.png (letter-size sign to print and put on the front desk)
"""
import sys
import qrcode
from PIL import Image, ImageDraw, ImageFont

DEFAULT_URL = "https://kinos08.github.io/takeoff-grab-download/vet-intake-form/"
url = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_URL

# --- plain QR code ---
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=12, border=4)
qr.add_data(url)
qr.make(fit=True)
qr_img = qr.make_image(fill_color="#1f2933", back_color="white").convert("RGB")
qr_img.save("intake-form-qr.png")

# --- printable sign (8.5 x 11 in at 150 dpi) ---
W, H = 1275, 1650
sign = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(sign)

def font(size, bold=False):
    for name in (["DejaVuSans-Bold.ttf"] if bold else ["DejaVuSans.ttf"]):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()

def center(text, y, f, fill="#1f2933"):
    w = d.textlength(text, font=f)
    d.text(((W - w) / 2, y), text, font=f, fill=fill)

d.rectangle([0, 0, W, 170], fill="#5b8fd6")
center("Crestwood Court Veterinary Clinic", 50, font(56, True), "white")
center("New Patient Intake Form", 230, font(64, True))
center("Scan with your phone's camera to fill it out", 330, font(40), "#5f6b7a")
center("before your appointment", 385, font(40), "#5f6b7a")

qsize = 760
q = qr_img.resize((qsize, qsize), Image.NEAREST)
sign.paste(q, ((W - qsize) // 2, 470))

center("No app needed. Tap \"Send to Clinic\" when you're done.", 1290, font(34), "#5f6b7a")
center("Or ask the front desk to email you the link.", 1340, font(34), "#5f6b7a")
center("211 NE Crestwood Court, Vancouver, WA 98684  ·  360-254-8811", 1480, font(30), "#5f6b7a")
center(url, 1540, font(26), "#3f6fb3")

sign.save("intake-form-sign.png")
print("Wrote intake-form-qr.png and intake-form-sign.png for:", url)
