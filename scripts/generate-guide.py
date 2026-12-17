"""Genera el PDF descargable. Requiere `python -m pip install reportlab`."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

CREAM = colors.HexColor("#F2E7DC")
ROSE = colors.HexColor("#C98F94")
COCOA = colors.HexColor("#5B4038")
IVORY = colors.HexColor("#FFFDFC")
OUTPUT = Path(__file__).parent.parent / "public" / "downloads" / "guia-elegir-tarta.pdf"


def draw_page(canvas, document):
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(CREAM)
    canvas.rect(0, 0, width, height, fill=1, stroke=0)
    canvas.setFillColor(IVORY)
    canvas.rect(12 * mm, 12 * mm, width - 24 * mm, height - 24 * mm, fill=1, stroke=0)
    canvas.setFillColor(ROSE)
    canvas.rect(12 * mm, 12 * mm, width - 24 * mm, 3 * mm, fill=1, stroke=0)
    if document.page > 1:
        canvas.setStrokeColor(CREAM)
        canvas.line(24 * mm, 19 * mm, width - 24 * mm, 19 * mm)
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(COCOA)
        canvas.drawString(24 * mm, 14.5 * mm, "DULCE ATELIER · EL RINCÓN DULCE")
        canvas.drawRightString(width - 24 * mm, 14.5 * mm, f"GUÍA PRÁCTICA · {document.page - 1}")
    canvas.restoreState()


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4, rightMargin=24 * mm, leftMargin=24 * mm,
        topMargin=24 * mm, bottomMargin=23 * mm,
        title="Guía práctica para elegir la tarta perfecta",
        author="Dulce Atelier · El Rincón Dulce",
    )
    base = getSampleStyleSheet()
    eyebrow = ParagraphStyle("Eyebrow", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=9, leading=13, textColor=ROSE, spaceAfter=10, charSpace=1.3)
    cover = ParagraphStyle("Cover", parent=base["Title"], fontName="Times-Italic", fontSize=38, leading=44, textColor=COCOA, alignment=0, spaceAfter=16)
    h1 = ParagraphStyle("Section", parent=base["Heading1"], fontName="Times-Roman", fontSize=28, leading=34, textColor=COCOA, spaceAfter=12)
    body = ParagraphStyle("Body", parent=base["BodyText"], fontName="Helvetica", fontSize=10.3, leading=16, textColor=colors.HexColor("#594740"), spaceAfter=9)
    small = ParagraphStyle("Small", parent=body, fontSize=8.6, leading=13)
    question = ParagraphStyle("Question", parent=body, fontName="Helvetica-Bold", fontSize=10, leading=15, spaceAfter=4)
    story = [Spacer(1, 22 * mm), Paragraph("GUÍA PRÁCTICA · EL RINCÓN DULCE", eyebrow),
             Paragraph("Elige la tarta perfecta<br/>para tu celebración", cover), Spacer(1, 8 * mm)]
    rule = Table([[""]], colWidths=[155 * mm], rowHeights=[1.2])
    rule.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), COCOA)]))
    story += [rule, Spacer(1, 12 * mm), Paragraph("Una guía serena para ordenar ideas, invitados, sabores y preguntas antes de consultar.", body),
              Spacer(1, 5 * mm), Paragraph("DULCE ATELIER  |  EL RINCÓN DULCE", eyebrow), Spacer(1, 42 * mm)]
    callout = Table([[Paragraph("<b>Cómo usarla</b><br/>Guarda estas páginas como punto de partida. La oferta, disponibilidad, precios, ingredientes, alérgenos y condiciones deben confirmarse directamente con el obrador.", body)]], colWidths=[155 * mm])
    callout.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CREAM), ("BOX", (0, 0), (-1, -1), 0.5, ROSE), ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12), ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    story += [callout, PageBreak()]

    def section(label, title, paragraphs, prompts):
        story.extend([Paragraph(label, eyebrow), Paragraph(title, h1)])
        story.extend(Paragraph(text, body) for text in paragraphs)
        story.extend([Spacer(1, 4 * mm), Paragraph("ANOTA TUS IDEAS", eyebrow)])
        rows = [[Paragraph(prompt, question), Paragraph("________________________________________________________", small)] for prompt in prompts]
        table = Table(rows, colWidths=[56 * mm, 99 * mm], rowHeights=[14 * mm] * len(rows))
        table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8F2ED")), ("GRID", (0, 0), (-1, -1), 0.4, CREAM), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
        story.append(table)

    section("01  ·  LA OCASIÓN", "Empieza por el momento", [
        "<b>¿Qué celebras?</b> Cumpleaños, aniversario, reunión familiar u otra ocasión. El tipo de encuentro orienta el tono, la presentación y el papel que tendrá la tarta.",
        "<b>¿Qué papel tendrá la tarta?</b> ¿Será el postre principal, compartirá mesa con otros dulces o formará parte de una mesa dulce? Esta respuesta ayuda a pensar en cantidad y presentación.",
        "<b>¿Qué ambiente imaginas?</b> Elige dos o tres palabras —clásico, luminoso, sencillo, alegre o delicado— que ayuden a describir el estilo sin limitar demasiado la propuesta.",
        "Anota la fecha y el lugar. Compartir una fecha no confirma disponibilidad; consúltala expresamente antes de cerrar."],
        ["Ocasión", "Fecha e invitados aproximados", "Estilo o palabras clave"])
    story.append(PageBreak())
    section("02  ·  TAMAÑO Y SABOR", "Piensa en quienes la comparten", [
        "El número de invitados orienta, pero no determina por sí solo el tamaño. Considera si habrá otros postres, cómo se servirá la tarta y si esperas que algunas personas repitan.",
        "Pide dimensiones y una estimación de porciones adaptada a tu celebración. El corte, la forma y la altura pueden cambiar el resultado: no existe una equivalencia universal entre tamaño y raciones.",
        "Para elegir el sabor, piensa en las preferencias de quien celebra, el menú y el perfil que apetece. Pregunta qué combinaciones ofrece realmente el obrador y qué componentes tiene cada una.",
        "Si hay alergias o restricciones alimentarias, comunícalas antes y solicita información sobre ingredientes, trazas y manipulación. No des por segura una adaptación sin confirmación del responsable del producto."],
        ["¿Qué tamaño y cuántas raciones recomiendan?", "¿Qué sabores están disponibles realmente?", "¿Qué información de ingredientes necesito?", "¿Hay alergias o restricciones que comunicar?"])
    story.append(PageBreak())
    section("03  ·  DISEÑO Y CONSULTA", "Convierte la idea en una propuesta clara", [
        "Usa una o dos imágenes como referencia. Explica qué te atrae —paleta, textura, forma o detalle— y qué elementos pueden adaptarse. Una fotografía inspira, pero no garantiza una réplica exacta.",
        "Comparte fecha, ocasión, invitados, estilo, preferencias de sabor y presupuesto orientativo si quieres. Pregunta qué variables afectan al precio y solicita que las condiciones queden por escrito.",
        "Antes de aceptar, confirma disponibilidad, diseño, tamaño, sabor, precio total, condiciones de pago y logística aplicable. Una consulta no significa que el pedido esté reservado.",
        "<b>Lista de comprobación</b><br/>□ Fecha y disponibilidad confirmadas<br/>□ Dimensiones y raciones explicadas<br/>□ Diseño y cambios acordados<br/>□ Sabor e ingredientes consultados<br/>□ Precio y condiciones por escrito<br/>□ Entrega o recogida confirmada"],
        ["La duda más importante que quiero resolver", "Qué detalle es imprescindible", "Qué puede ser flexible"])
    story.extend([Spacer(1, 6 * mm), Paragraph("Guarda esta guía para preparar tu próxima consulta. Es orientativa y no sustituye la información específica del obrador.", small)])
    doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
    print(f"PDF generado: {OUTPUT}")


if __name__ == "__main__":
    main()
