# -*- coding: utf-8 -*-
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
)
from reportlab.lib.enums import TA_CENTER


def generate_interview_report(filepath, interview, user, answers):
    """
    interview: sqlite Row with role, difficulty, company, overall_score, performance_level, started_at
    user: sqlite Row with full_name, email
    answers: list of dicts with question, user_answer, grammar_score, keyword_score,
             similarity_score, completeness_score, overall_score, strengths, weaknesses, suggestions
    """
    doc = SimpleDocTemplate(
        filepath, pagesize=A4,
        topMargin=1.5 * cm, bottomMargin=1.5 * cm,
        leftMargin=1.8 * cm, rightMargin=1.8 * cm
    )
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle", parent=styles["Title"], fontSize=22, textColor=colors.HexColor("#4F46E5"),
        alignment=TA_CENTER, spaceAfter=6
    )
    subtitle_style = ParagraphStyle(
        "SubtitleStyle", parent=styles["Normal"], fontSize=11, textColor=colors.HexColor("#6B7280"),
        alignment=TA_CENTER, spaceAfter=20
    )
    heading_style = ParagraphStyle(
        "HeadingStyle", parent=styles["Heading2"], textColor=colors.HexColor("#1F2937"),
        spaceBefore=14, spaceAfter=8
    )
    body_style = ParagraphStyle(
        "BodyStyle", parent=styles["Normal"], fontSize=10, leading=14, spaceAfter=6
    )
    label_style = ParagraphStyle(
        "LabelStyle", parent=styles["Normal"], fontSize=10, textColor=colors.HexColor("#4F46E5"),
        fontName="Helvetica-Bold", spaceBefore=4
    )

    elements = []
    elements.append(Paragraph("AI Interview Coach", title_style))
    elements.append(Paragraph("Mock Interview Performance Report", subtitle_style))

    info_data = [
        ["Candidate", user["full_name"]],
        ["Email", user["email"]],
        ["Job Role", interview["role"]],
        ["Difficulty", interview["difficulty"]],
        ["Company Mode", interview["company"]],
        ["Date", str(interview["started_at"])[:16]],
        ["Overall Score", f"{interview['overall_score']} / 100"],
        ["Performance Level", interview["performance_level"]],
    ]
    info_table = Table(info_data, colWidths=[5 * cm, 10 * cm])
    info_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#EEF2FF")),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#4F46E5")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E5E7EB")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 16))

    # Score breakdown table
    elements.append(Paragraph("Score Breakdown", heading_style))
    avg_grammar = round(sum(a["grammar_score"] for a in answers) / len(answers), 1) if answers else 0
    avg_keyword = round(sum(a["keyword_score"] for a in answers) / len(answers), 1) if answers else 0
    avg_similarity = round(sum(a["similarity_score"] for a in answers) / len(answers), 1) if answers else 0
    avg_completeness = round(sum(a["completeness_score"] for a in answers) / len(answers), 1) if answers else 0

    score_data = [
        ["Metric", "Average Score"],
        ["Grammar", f"{avg_grammar} / 100"],
        ["Keyword Match", f"{avg_keyword} / 100"],
        ["Semantic Similarity", f"{avg_similarity} / 100"],
        ["Completeness", f"{avg_completeness} / 100"],
        ["Overall", f"{interview['overall_score']} / 100"],
    ]
    score_table = Table(score_data, colWidths=[8 * cm, 7 * cm])
    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4F46E5")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E5E7EB")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F9FAFB")]),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    elements.append(score_table)
    elements.append(PageBreak())

    # Question-wise details
    elements.append(Paragraph("Question-wise Evaluation", heading_style))
    for idx, a in enumerate(answers, start=1):
        elements.append(Paragraph(f"Q{idx}. {a['question']}", label_style))
        elements.append(Paragraph(f"<b>Your Answer:</b> {a['user_answer'] or '(No answer submitted)'}", body_style))
        elements.append(Paragraph(
            f"<b>Score:</b> {a['overall_score']}/100 &nbsp;&nbsp; "
            f"Grammar: {a['grammar_score']} | Keywords: {a['keyword_score']} | "
            f"Similarity: {a['similarity_score']} | Completeness: {a['completeness_score']}",
            body_style
        ))
        if a.get("strengths"):
            elements.append(Paragraph(f"<b>Strengths:</b> {'; '.join(a['strengths'])}", body_style))
        if a.get("weaknesses"):
            elements.append(Paragraph(f"<b>Weaknesses:</b> {'; '.join(a['weaknesses'])}", body_style))
        if a.get("suggestions"):
            elements.append(Paragraph(f"<b>Suggestions:</b> {'; '.join(a['suggestions'])}", body_style))
        elements.append(Spacer(1, 10))

    elements.append(Spacer(1, 14))
    footer_style = ParagraphStyle(
        "Footer", parent=styles["Normal"], fontSize=9, textColor=colors.HexColor("#9CA3AF"),
        alignment=TA_CENTER
    )
    elements.append(Paragraph("Generated by AI Interview Coach — Practice makes perfect!", footer_style))

    doc.build(elements)
    return filepath
