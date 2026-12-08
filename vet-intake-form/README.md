# Crestwood Court Veterinary Clinic – Digital Intake Form

A digital version of the paper new-patient intake form. No server, no account, no app:
it is one HTML file that works on any phone or computer.

## What's in this folder

| File | What it is |
|---|---|
| `index.html` | The intake form. Open it in any browser. |
| `intake-form-qr.png` | Plain QR code that opens the form. |
| `intake-form-sign.png` | Letter-size "scan me" sign for the front desk / exam rooms. Print it. |
| `make_qr.py` | Regenerates the QR code and sign for any link (see below). |

## How clients use it

1. They scan the QR code (or tap the link from an email) and fill out the form on their phone.
2. They tap **Send to Clinic**. Their email app opens with every answer already filled in,
   addressed to `cw.receptionist@thrivepet.com`. They hit Send.
3. If their phone won't open an email, **Copy my answers** copies the whole form as text to
   paste anywhere, and **Print / Save as PDF** makes a clean paper or PDF copy.

The payment policy is shown with a required "I agree" checkbox and a typed signature plus date.

## Three ways to get it to clients

**Email it.** Attach `index.html` to an email, or send the link once it is hosted (below).
Suggested wording: *"Please fill out our new patient form before your visit: [link].
It takes about 3 minutes and sends straight to us."*

**QR code.** Print `intake-form-sign.png` and put it at the front desk, in the waiting area,
or on appointment reminder cards.

**Tablet at the front desk.** Open `index.html` on any tablet; Send to Clinic works there too.

## Hosting the form (so the QR code and link work)

The QR code currently points to:

    https://kinos08.github.io/takeoff-grab-download/vet-intake-form/

That address works once GitHub Pages is turned on for this repository
(repository Settings → Pages → Source: *Deploy from a branch*, branch *main*, folder */ (root)*).

If the clinic would rather host it on its own website, upload `index.html` there and regenerate
the QR code for the new address:

    pip install qrcode pillow
    python3 make_qr.py https://www.example-clinic.com/intake

That rewrites `intake-form-qr.png` and `intake-form-sign.png`.

## Changing the receiving email

Open `index.html` in a text editor and change the line near the bottom:

    const CLINIC_EMAIL = "cw.receptionist@thrivepet.com";
