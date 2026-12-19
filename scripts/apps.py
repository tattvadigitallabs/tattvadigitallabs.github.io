"""
The app registry: every app is declared once here, and the home directory, /apps/ catalogue, product page,
privacy page and support page are generated from it.

Adding an app:
  1. Add its icon to assets/brand/<slug>-icon.svg and screenshots (450×1000 JPG) to assets/img/.
  2. Add an entry to APPS below (pick an existing category or add one to CATEGORIES).
  3. Add its privacy text to content/privacy/<slug>.html.
  4. Run: python3 scripts/build_site.py .
"""
from _faqs import ic_faq, fc_faq, general_faq

CATEGORIES = [
    {"id": "documents", "name": "Documents", "desc": "PDFs, scans and forms"},
    {"id": "photos", "name": "Photos & media", "desc": "Size, quality and sharing"},
    {"id": "money", "name": "Money", "desc": "Calculations you can trust"},
    {"id": "business", "name": "Business", "desc": "Daily accounts and records"},
]

pdf_faq = [
    ("Are my files uploaded anywhere?", "No. Every tool runs on your phone and the app has no internet permission. Your PDFs, scans and passwords never leave the device."),
    ("Will compressing go over my size limit?", "Never. If the limit can't be reached while keeping the text readable, the app tells you the smallest readable size and offers the best next step, such as the nearest limit that works, black &amp; white, or splitting the file."),
    ("Does merging or making a PDF reduce quality?", "No. Merge, Split and Organize copy pages exactly, and photos are added at original quality. Only Compress makes a file smaller, and only when you ask."),
    ("Can it open password-protected PDFs?", "Yes, if you know the password. Bank statements and e-Aadhaar PDFs open after you enter it, and Unlock can save a copy without the password. The app never guesses or cracks passwords."),
    ("Where are files saved?", "PDFs go to <code>Download/Tattva PDF</code> and images to <code>Pictures/Tattva PDF</code>, or anywhere you choose with “Save to…”."),
    ("Can I use it to open PDFs from WhatsApp or email?", "Yes. Choose “Open with Tattva PDF Tools” to view the PDF, then use any tool on it."),
]

kb_faq = [
    ("Does my data go to a server?", "No. The khata is stored only on your phone and the app has no internet permission. Entries leave the phone only when you share a day or a report, or save a backup."),
    ("What if I lose my phone?", "Back up to Google Drive or any folder with one tap, or turn on daily auto-backup. On a new phone, choose Restore from backup."),
    ("Can I send the day on WhatsApp?", "Yes. After you submit a day, tap Share on WhatsApp. It sends the entries in the familiar format (\u201c400/- Lunch\u201d) with the day total. If you change a day after sharing, the app sends an \u201c(Updated)\u201d message."),
    ("Can I bring in my old entries?", "Yes. Import a CSV saved from Excel or Google Sheets. Download the sample file, fill it, and check the preview before anything is saved. Lines already in the book are skipped."),
    ("Can I change an old entry?", "Yes. Edited entries are marked \u201cedited\u201d and the change history keeps the old value, so totals never change silently."),
    ("Is it only for one kind of business?", "No. Use one project per shop, office, site, branch or your home. Accounts can be suppliers, staff or kinds of expense like Rent or Fuel."),
]

epf_faq = [
    ("Is this an official EPFO app?", "No. EPF Tracker is made by Tattva Digital Labs and isn't affiliated with EPFO or the Government of India. It reads your data from EPFO's official Member Passbook site (passbook.epfindia.gov.in), using your own login, on your phone."),
    ("Is my EPFO password safe?", "You type it into the app and it goes straight from your phone to EPFO's site, like signing in on a browser. It is never sent to us; we have no servers that could receive it. If you turn on Remember UAN and password, it is saved only on your phone, encrypted with its own Android Keystore key, and the app then opens only with your fingerprint, face or phone PIN. You can forget it from Profile at any time."),
    ("Why do I type a captcha and OTP every time?", "EPFO asks for them on every sign-in. The app shows you EPFO's captcha and you type it yourself; it never tries to solve it. Android can offer to fill in the OTP from EPFO's SMS, but only after you approve it."),
    ("Why does a refresh take a while?", "EPFO's site is often slow, sometimes a minute or more just to open. The app keeps going in the background with a notification, signs out of EPFO when it's done, and tells you what changed. If EPFO fails part-way, your saved data is kept as it was."),
    ("What does \u201cNot transferred\u201d mean?", "That money is still under a past employer's Member ID. Transferring it into your current Member ID (Form 13, online) keeps your service continuous, which matters for tax-free withdrawal and pension."),
    ("How does the calculator work?", "It projects your EPF at retirement from your basic pay, yearly raise, current balance and the latest interest rate (8.25%). It's filled in from your EPF data and you can change anything. It's an estimate, not a promise."),
]

APPS = [
    {
        "slug": "epf-tracker",
        "name": "EPF Tracker",
        "icon": "/assets/brand/epf-tracker-icon.svg",
        "category": "money",
        "status": "soon",
        "released": "2026-12-13",
        "tagline": "Your EPF balance across every employer, a passbook you can read, and a retirement calculator.",
        "summary": "Sign in to EPFO's Member Passbook site from the app and see your total PF balance, every employer and Member ID, each year's passbook in plain words, and what you could retire with. Your data stays on your phone.",
        "tags": ["Every employer, one balance", "Readable passbook", "Retirement calculator"],
        "keywords": "epf pf epfo uan passbook balance provident fund pension eps member id form 13 transfer retirement calculator",
        "shots": ["epf-overview", "epf-passbook"],
        "faq": epf_faq,
        "support_tip": "Tip: in the app, Profile \u2192 About &amp; support fills in your app version and phone model",
        "privacy_updated": "13 December 2026",
        "page": {
            "title": "EPF Tracker: your EPF balance, passbook and retirement estimate",
            "desc": "See your EPF balance across every employer, read your passbook in plain words, spot old accounts you never transferred, and estimate your retirement corpus. Your data stays on your phone.",
            "og": "/assets/img/epf-og.png",
            "h1": "Your EPF,", "h1_em": "all in one place.",
            "lead": "Sign in to EPFO's Member Passbook site from the app, and see every employer, every Member ID and every passbook entry, added up and explained.",
            "assure": ["Stays on your phone", "Fingerprint lock", "Not affiliated with EPFO"],
            "stage": ["epf-overview", "epf-passbook"],
            "floats": [("+\u20b912,650", "New contribution: Oct 2026"), ("3 employers", "One balance")],
            "proof": [("Every", "employer and Member ID"), ("Each year's", "passbook, in plain words"), ("Background", "refresh with alerts"), ("0 bytes", "sent to our servers")],
            "features": [
                {"kicker": "One balance", "title": "Every employer under your UAN, added up.",
                 "body": "Your total PF balance, your share and your employer's, and the pension (EPS) part, across every job you've had. Each employer shows its own balance and status.",
                 "ticks": ["Current, not transferred and closed accounts", "Total service and joining dates", "What changed since your last refresh"],
                 "shots": ["epf-overview", "epf-accounts"]},
                {"kicker": "A passbook you can read", "title": "Every deposit, interest credit and withdrawal.",
                 "body": "Each year at a glance: opening balance, contributions, withdrawals, interest and closing balance. Every entry says what it was, in plain words.",
                 "ticks": ["Filter by contributions, interest, withdrawals or transfers", "Wage month, deposit date and your share for each entry", "Every year EPFO shows, for every employer"],
                 "shots": ["epf-passbook", "epf-detail"]},
                {"kicker": "Checks and a calculator", "title": "Know when something looks off. See where you're headed.",
                 "body": "The app points out old accounts you never transferred, interest that hasn't been credited and KYC gaps. The calculator projects your EPF at retirement, filled in from your own data.",
                 "ticks": ["Alerts for missed deposits", "Change pay, raise, retirement age or VPF to compare", "Comfortable in the dark"],
                 "shots": ["epf-checks", "epf-calculator"]},
            ],
            "steps": [("Connect with EPFO", "Type your UAN, password and EPFO's captcha, then the OTP EPFO sends."),
                      ("Let it read", "The app reads your balances, service history and passbooks, then signs out of EPFO."),
                      ("See it all", "Your balance, every employer, every passbook year, and a retirement estimate.")],
            "trust_title": "Your EPF data stays on your phone.",
            "trust_body": "You sign in on your own phone, directly with EPFO. What the app reads is stored encrypted on the phone and nowhere else. Save your UAN and password only if you want to: they're encrypted on the phone, and the app opens only with your fingerprint or PIN. Nothing is sent to us.",
            "tiles": [("Encrypted", "Key kept in Android Keystore"), ("Direct to EPFO", "No servers in between"), ("Fingerprint lock", "Opens only for you"), ("Delete anytime", "One tap in Profile")],
            "gallery": [("epf-overview", "Every employer, one balance"), ("epf-accounts", "Every job and Member ID"), ("epf-passbook", "A passbook you can read"), ("epf-calculator", "Your retirement estimate"), ("epf-dark", "Comfortable in the dark")],
        },
    },
    {
        "slug": "kharcha-book",
        "name": "Kharcha Book",
        "icon": "/assets/brand/kharcha-book-icon.svg",
        "category": "business",
        "status": "soon",
        "released": "2026-11-29",
        "tagline": "Daily expense khata for any business. Ledger per account, WhatsApp share, PDF and Excel reports.",
        "summary": "Write the whole day's spending on one screen, keep a ledger for every supplier and person you pay, send the day on WhatsApp in the format you already use, and export PDF or Excel reports. The khata stays on your phone.",
        "tags": ["One-screen day sheet", "WhatsApp share", "PDF & Excel reports"],
        "keywords": "kharcha khata expense ledger business daily accounts site shop office whatsapp pdf excel csv",
        "shots": ["kharcha-daysheet", "kharcha-day"],
        "faq": kb_faq,
        "support_tip": "Tip: before switching phones, use Settings → Back up now",
        "privacy_updated": "28 November 2026",
        "page": {
            "title": "Kharcha Book: daily expense khata for any business",
            "desc": "Write the day's spending in one go, keep a ledger per account, share the day on WhatsApp and export PDF or Excel reports. Free, no ads, stays on your phone.",
            "og": "/assets/img/kharcha-og.png",
            "h1": "Daily kharcha,", "h1_em": "sorted.",
            "lead": "Enter the whole day on one screen, keep a ledger for every supplier and person you pay, and send the day to family or partners on WhatsApp, in the format you already use.",
            "assure": ["Stays on your phone", "No ads, no account", "Free"],
            "stage": ["kharcha-daysheet", "kharcha-day"],
            "floats": [("Total: 17,710/-", "Shared on WhatsApp"), ("5 lines", "in under a minute")],
            "proof": [("1 screen", "for the whole day"), ("Every", "account has a ledger"), ("PDF + Excel", "reports"), ("0 bytes", "sent to any server")],
            "features": [
                {"kicker": "The day sheet", "title": "The whole day on one screen.",
                 "body": "Type a few letters, pick the account, enter the amount. Debit by default, Credit when money comes back. Remarks are one tap away when you need them.",
                 "ticks": ["Back-dated entries for any earlier day", "Day total updates as you type", "Accounts come from your list, so no spelling mix-ups"],
                 "shots": ["kharcha-daysheet", "kharcha-project"]},
                {"kicker": "Share and report", "title": "Send the day on WhatsApp. Reports in PDF and Excel.",
                 "body": "After you submit a day, share it as a WhatsApp message with every entry and the day total. For the month, for one account or any dates, make a PDF or Excel report.",
                 "ticks": ["Changed a day after sharing? It sends an \u201c(Updated)\u201d message", "Whole project, every account, or one account's statement", "Share to WhatsApp, Gmail or Drive, or save to the phone"],
                 "shots": ["kharcha-day", "kharcha-reports"]},
                {"kicker": "A ledger for every account", "title": "Suppliers, staff, fuel, rent. Each with a running balance.",
                 "body": "Open any account to see every payment, day by day, with the running balance. Edits are marked and the old value is kept, so totals never change silently.",
                 "ticks": ["Search by amount, remarks or date", "Statement with opening and closing balance", "Import old entries from Excel or Google Sheets"],
                 "shots": ["kharcha-ledger", "kharcha-import"]},
            ],
            "steps": [("Add your accounts", "Suppliers, staff, or kinds of expense like Rent or Fuel."),
                      ("Write the day", "One line per payment: account, amount, optional remarks."),
                      ("Share or report", "Send the day on WhatsApp, or make a PDF or Excel report.")],
            "trust_title": "Your khata stays on your phone.",
            "trust_body": "The app has no internet permission, no ads and no account. Back up to Google Drive or any folder you choose, and lock the app with your fingerprint if you like.",
            "tiles": [("On-device", "No internet permission"), ("No accounts", "Nothing to sign up for"), ("Backups", "To Drive or any folder"), ("App lock", "Fingerprint or screen lock")],
            "gallery": [("kharcha-daysheet", "The whole day on one screen"), ("kharcha-day", "Share the day on WhatsApp"), ("kharcha-ledger", "A ledger for every account"), ("kharcha-reports", "PDF and Excel reports"), ("kharcha-day-dark", "Comfortable in the dark")],
        },
    },
    {
        "slug": "pdf-tools",
        "name": "Tattva PDF Tools",
        "icon": "/assets/brand/pdf-tools-icon.svg",
        "category": "documents",
        "status": "soon",
        "released": "2026-11-28",
        "tagline": "Compress PDFs to any size limit, scan, merge, split and unlock. Fully offline.",
        "summary": "Get documents ready for any form or exam portal: compress to an exact size (never over the limit), scan to PDF, put an ID card on one page, merge, split, organize, lock and unlock.",
        "tags": ["Exact-size compression", "Scanner", "Merge & split", "PDF viewer"],
        "keywords": "pdf compress 100kb 200kb merge split scan unlock password aadhaar id card viewer",
        "shots": ["pdf-home", "pdf-result"],
        "faq": pdf_faq,
        "support_tip": "Tip: if a file won't compress, the app explains why. Settings → Contact support fills in your device details",
        "privacy_updated": "28 November 2026",
        "page": {
            "title": "Tattva PDF Tools: compress PDFs to any size limit",
            "desc": "Compress PDFs to 100 KB, 200 KB or any size for forms and exam portals, never over the limit. Scan, merge, split, organize, lock and unlock. Fully offline.",
            "og": "/assets/img/pdf-og.png",
            "h1": "Any upload limit.", "h1_em": "Every time.",
            "lead": "Portal wants a PDF under 200&nbsp;KB? Pick the limit and Tattva lands just under it, readable and never over. Then scan, merge, split or unlock, all on your phone.",
            "assure": ["Your files stay on your phone", "No ads, no watermark", "Originals never touched"],
            "stage": ["pdf-home", "pdf-result"],
            "floats": [("1.6 MB → 97 KB", "94% smaller"), ("✓ Under 100 KB", "Never over your limit")],
            "proof": [("Never", "over your limit"), ("Original", "quality, until you compress"), ("9 tools", "in one app"), ("0 bytes", "ever uploaded")],
            "features": [
                {"kicker": "Compress to a size limit", "title": "Lands just under the limit. Stays readable.",
                 "body": "Text stays sharp: Tattva shrinks images first and only turns pages into images when there's no other way. If a limit is too small to stay readable, it says so and offers the best option instead of a blurry file.",
                 "ticks": ["Common portal limits, or any size", "Black &amp; white for even smaller files", "Already small enough? It keeps your original"],
                 "shots": ["pdf-compress", "pdf-advice"]},
                {"kicker": "Open and read any PDF", "title": "Open from WhatsApp or email. Read it. Fix it.",
                 "body": "“Open with Tattva PDF Tools” shows the document in a clean viewer, password-protected ones included, with every tool one tap away.",
                 "ticks": ["Pinch to zoom, page counter", "Unlocks bank statements and e-Aadhaar with your password", "Share in one tap"],
                 "shots": ["pdf-viewer", "pdf-organize"]},
                {"kicker": "Made for forms", "title": "Your ID card, front and back, on one page.",
                 "body": "Scan both sides and Tattva places them on one A4 page at real card size, ready to print or upload. Photos are kept at original quality.",
                 "ticks": ["Built-in scanner with edge detection", "Make PDFs from photos or scans", "Merge, split, reorder, rotate, lock"],
                 "shots": ["pdf-idcard", "pdf-home"]},
            ],
            "steps": [("Pick a PDF or scan", "Choose a file, scan a document, or open a PDF from any app."),
                      ("Choose what to do", "Pick a size limit, or merge, split, organize, lock or unlock."),
                      ("Save or share", "Save to Downloads or share straight to the portal, email or WhatsApp.")],
            "trust_title": "Your documents never leave your phone.",
            "trust_body": "Aadhaar cards, bank statements, marksheets: everything is processed on the device. The app has no internet permission, no ads and no account.",
            "tiles": [("On-device", "Every tool runs offline"), ("No accounts", "Nothing to sign up for"), ("No watermark", "Your files stay yours"), ("Originals safe", "Never changed or deleted")],
            "gallery": [("pdf-home", "Every tool, one tap away"), ("pdf-compress", "Pick the portal's limit"), ("pdf-result", "Just under the limit"), ("pdf-viewer", "A clean PDF viewer"), ("pdf-dark", "Comfortable in the dark")],
        },
    },
    {
        "slug": "image-compressor",
        "name": "Tattva Image Compressor",
        "icon": "/assets/brand/image-compressor-icon.svg",
        "category": "photos",
        "status": "soon",
        "released": "2026-11-27",
        "tagline": "Compress photos to the exact size you need, with the best quality that fits. Entirely offline.",
        "summary": "Compress photos to the exact size you need, like 200&nbsp;KB for forms, exam and job portals, with the best quality that fits. Entirely offline.",
        "tags": ["Exact-size compression", "Batch of 50", "Before/after compare"],
        "keywords": "image photo compress resize jpeg kb form exam job portal batch",
        "shots": ["target", "target-results"],
        "faq": ic_faq,
        "support_tip": "Tip: in the app, Settings → Contact support fills in your device details",
        "privacy_updated": "27 November 2026",
        "page": "legacy:image_compressor",
    },
    {
        "slug": "finance-calculator",
        "name": "Tattva Finance Calculator",
        "icon": "/assets/brand/finance-calculator-icon.svg",
        "category": "money",
        "status": "soon",
        "released": "2026-11-27",
        "tagline": "EMI, SIP, income tax, FD, PPF and GST, with every result explained. Entirely offline.",
        "summary": "EMI, SIP, income tax, FD, PPF, GST and more, with every result explained: the method, the assumptions, and what the number means for you. Entirely offline.",
        "tags": ["Calculation Passport", "What-if scenarios", "13 calculators"],
        "keywords": "finance emi sip income tax fd ppf gst loan calculator india lakh crore",
        "shots": ["finance-emi", "finance-passport"],
        "faq": fc_faq,
        "support_tip": "Tip: found a number that looks wrong? Settings → Contact support, and include a screenshot",
        "privacy_updated": "27 November 2026",
        "page": "legacy:finance",
    },
]

GENERAL_FAQ = general_faq


def by_category():
    """[(category, [apps])] in CATEGORIES order, skipping empty categories."""
    return [(c, [a for a in APPS if a["category"] == c["id"]]) for c in CATEGORIES if any(a["category"] == c["id"] for a in APPS)]


def newest():
    return sorted(APPS, key=lambda a: a["released"], reverse=True)[0]


def category(cid):
    return next(c for c in CATEGORIES if c["id"] == cid)
