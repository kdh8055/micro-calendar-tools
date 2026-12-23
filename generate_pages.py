import os

BASE_URL = "https://micro-calendar-tools.kdh8055.workers.dev"

PRESETS = [
    ("2027-monthly-calendar-svg", "2027 Monthly Calendar Printable SVG Generator", "monthly", "letter-l", 2027, 1, 0, 10, "Download crisp 2027 monthly calendar SVG templates in US Letter landscape."),
    ("2028-monthly-calendar-svg", "2028 Monthly Calendar Printable SVG Generator", "monthly", "letter-l", 2028, 1, 0, 10, "Generate 2028 printable monthly calendar SVGs for planners and Etsy shops."),
    ("2027-a4-calendar-monday-start", "2027 A4 Calendar (Monday Start) SVG Maker", "monthly", "a4-l", 2027, 1, 1, 10, "Create European A4 landscape 2027 monthly calendar SVGs starting on Monday."),
    ("habit-tracker-printable-svg", "Monthly Habit Tracker Printable SVG Generator", "habit", "letter-p", 2027, 1, 0, 12, "Generate 31-day monthly habit tracker grid SVG templates for printing or GoodNotes."),
    ("a5-habit-tracker-planner-svg", "A5 Habit Tracker Insert SVG Generator", "habit", "a5-p", 2027, 1, 1, 10, "Printable A5 planner habit tracker insert SVG for ring binders and journals."),
    ("january-2027-calendar-svg", "January 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 1, 0, 10, "Clean January 2027 printable calendar SVG ready for Illustrator and Canva."),
    ("february-2027-calendar-svg", "February 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 2, 0, 10, "Clean February 2027 printable calendar SVG with notes section."),
    ("march-2027-calendar-svg", "March 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 3, 0, 10, "Minimal March 2027 monthly calendar SVG template for US Letter."),
    ("april-2027-calendar-svg", "April 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 4, 0, 10, "Editable April 2027 monthly calendar SVG in exact pt dimensions."),
    ("may-2027-calendar-svg", "May 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 5, 0, 10, "Printable May 2027 calendar grid SVG template."),
    ("june-2027-calendar-svg", "June 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 6, 0, 10, "Clean June 2027 printable monthly calendar SVG."),
    ("july-2027-calendar-svg", "July 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 7, 0, 10, "Editable July 2027 monthly calendar SVG template."),
    ("august-2027-calendar-svg", "August 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 8, 0, 10, "Printable August 2027 monthly calendar SVG for planners."),
    ("september-2027-calendar-svg", "September 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 9, 0, 10, "Clean September 2027 calendar template SVG."),
    ("october-2027-calendar-svg", "October 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 10, 0, 10, "Minimal October 2027 printable calendar SVG."),
    ("november-2027-calendar-svg", "November 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 11, 0, 10, "Editable November 2027 monthly calendar SVG."),
    ("december-2027-calendar-svg", "December 2027 Calendar Template SVG", "monthly", "letter-l", 2027, 12, 0, 10, "Printable December 2027 calendar template SVG."),
    ("a4-portrait-calendar-svg", "A4 Portrait Monthly Calendar SVG Generator", "monthly", "a4-p", 2027, 1, 1, 10, "Generate vertical A4 portrait monthly calendar SVGs."),
    ("a4-habit-tracker-15-rows", "15-Row Habit Tracker A4 SVG Template", "habit", "a4-l", 2027, 1, 1, 15, "Wide landscape 15-habit monthly tracker grid SVG for A4 printing."),
    ("us-letter-portrait-calendar", "US Letter Portrait Calendar SVG Maker", "monthly", "letter-p", 2027, 1, 0, 10, "Create vertical 8.5x11 inch US Letter monthly calendar SVGs."),
]

os.makedirs("templates", exist_ok=True)
with open("index.html", "r", encoding="utf-8") as f:
    base_html = f.read()

urls = [f"{BASE_URL}/"]

for slug, title, mode, paper, year, month, ws, rows, desc in PRESETS:
    page = base_html
    page = page.replace("<title>Free Printable Calendar &amp; Habit Tracker SVG Generator (2026–2028)</title>", f"<title>Free {title}</title>")
    page = page.replace('content="Generate clean printable monthly calendars and 30-day habit trackers in US Letter, A4, or A5. Export editable SVG files with exact pt artboards for Illustrator, Canva, and GoodNotes."', f'content="{desc}"')
    page = page.replace("<h1>Printable Calendar &amp; Habit Tracker SVG Generator</h1>", f"<h1>{title}</h1>")
    page = page.replace(f'<option value="{mode}">', f'<option value="{mode}" selected>')
    page = page.replace(f'<option value="{paper}">', f'<option value="{paper}" selected>')
    page = page.replace('id="year" type="number" min="2025" max="2035" value="2027"', f'id="year" type="number" min="2025" max="2035" value="{year}"')
    page = page.replace(f'<option value="{month}">', f'<option value="{month}" selected>')
    page = page.replace(f'<option value="{ws}">', f'<option value="{ws}" selected>')
    page = page.replace('id="habitRows" type="number" min="4" max="20" value="10"', f'id="habitRows" type="number" min="4" max="20" value="{rows}"')

    links_html = '<div style="margin-top:24px;font-size:12px;line-height:1.8;color:#9aa3b2;"><strong>More Calendar &amp; Tracker SVGs:</strong> '
    links_html += " · ".join([f'<a href="/templates/{s}.html" style="color:#38bdf8;text-decoration:none;">{t.replace("Free ","").replace(" Generator","")}</a>' for s, t, *_ in PRESETS])
    links_html += '</div>'
    page = page.replace("<!-- Future AdSense / Gumroad slot -->", links_html + "\n    <!-- Future AdSense / Gumroad slot -->")

    with open(f"templates/{slug}.html", "w", encoding="utf-8") as out:
        out.write(page)
    urls.append(f"{BASE_URL}/templates/{slug}.html")

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc></url>\n"
sitemap += "</urlset>\n"

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap)
print(f"Generated {len(PRESETS)} Calendar & Tracker SEO pages.")
