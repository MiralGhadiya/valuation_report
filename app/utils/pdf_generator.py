from jinja2 import Environment, FileSystemLoader
from playwright.async_api import async_playwright
import os
import uuid

TEMPLATE_DIR = "app/templates"
OUTPUT_DIR = "generated_reports"
os.makedirs(OUTPUT_DIR, exist_ok=True)

env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))

def render_html(template_name: str, data: dict) -> str:
    template = env.get_template(template_name)
    print("Rendering HTML with template:", template_name)
    return template.render(**data)

async def generate_pdf_from_html(html_content: str) -> str:
    pdf_filename = f"{uuid.uuid4()}.pdf"
    pdf_path = os.path.join(OUTPUT_DIR, pdf_filename)

    print("Generating PDF:", pdf_filename)

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page()

        # Load HTML into page
        await page.set_content(html_content, wait_until="networkidle")

        # Generate PDF
        await page.pdf(
            path=pdf_path,
            format="A4",
            margin={"top": "20mm", "bottom": "20mm", "left": "10mm", "right": "10mm"},
            print_background=True
        )

        await browser.close()

    return pdf_path