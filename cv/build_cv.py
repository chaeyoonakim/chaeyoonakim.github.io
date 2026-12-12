"""Build the downloadable CV PDF (cv/Chaeyoon_Kim_CV.pdf).

This is a condensed version of cv/index.html (the /cv page), so update both when
the CV changes. The PDF is public and includes contact details.

Usage (from the repository root):
    pip install reportlab
    python cv/build_cv.py              # writes cv/Chaeyoon_Kim_CV.pdf
    python cv/build_cv.py out.pdf      # writes to another path
"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, KeepTogether, CondPageBreak)

INK = HexColor("#111111")
RULE = HexColor("#333333")
LINK = HexColor("#1a4fa0")
M = 56.69291  # 2 cm

name = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=24, leading=28,
                      alignment=TA_CENTER, textColor=INK)
contact = ParagraphStyle("contact", fontName="Helvetica", fontSize=9.5, leading=13,
                         alignment=TA_CENTER, textColor=INK)
summary = ParagraphStyle("summary", fontName="Helvetica", fontSize=9.7, leading=13.2,
                         alignment=TA_JUSTIFY, textColor=INK)
section = ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=11.5, leading=14,
                         textColor=INK)
head = ParagraphStyle("head", fontName="Helvetica-Bold", fontSize=10, leading=13,
                      textColor=INK)
head_r = ParagraphStyle("head_r", parent=head, alignment=TA_RIGHT)
sub = ParagraphStyle("sub", fontName="Helvetica-Bold", fontSize=9.6, leading=13,
                     textColor=INK, spaceBefore=4, spaceAfter=1)
bullet = ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.4, leading=12.6,
                        textColor=INK, leftIndent=12, bulletIndent=0,
                        bulletFontName="Helvetica", bulletFontSize=10, spaceAfter=3)
plain = ParagraphStyle("plain", fontName="Helvetica", fontSize=9.4, leading=12.6,
                       textColor=INK, spaceAfter=4)

W = A4[0] - 2 * M
story = []


def link(text, url):
    return f'<link href="{url}"><font color="#1a4fa0">{text}</font></link>'


def sec(title):
    story.append(CondPageBreak(90))
    story.append(Spacer(1, 8))
    story.append(Paragraph(title, section))
    story.append(HRFlowable(width="100%", thickness=1, color=RULE, spaceBefore=1, spaceAfter=6))


def entry(title, dates, bullets):
    t = Table([[Paragraph(title, head), Paragraph(dates, head_r)]],
              colWidths=[362.14, W - 362.14])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("LINEBELOW", (0, 0), (-1, -1), 0.75, RULE),
    ]))
    first = [t, Spacer(1, 2)] + ([Paragraph(bullets[0], bullet, bulletText="-")] if bullets else [])
    story.append(KeepTogether(first))
    for b in bullets[1:]:
        story.append(Paragraph(b, bullet, bulletText="-"))
    story.append(Spacer(1, 1))


def b(label, text):
    return f"<b>{label}</b> {text}"


story.append(Paragraph("Chaeyoon Kim", name))
story.append(Spacer(1, 2))
story.append(Paragraph(
    f'{link("chaeyoonakim@gmail.com", "mailto:chaeyoonakim@gmail.com")}&nbsp;&nbsp;|&nbsp;&nbsp;'
    f'+44 (0) 7856231406&nbsp;&nbsp;|&nbsp;&nbsp;LinkedIn {link("@chaeyoonakim", "https://www.linkedin.com/in/chaeyoonakim")}'
    f'&nbsp;&nbsp;|&nbsp;&nbsp;GitHub {link("@chaeyoonakim", "https://github.com/chaeyoonakim")}', contact))
story.append(Spacer(1, 14))
story.append(Paragraph(
    "Certified AI Ethicist and Data Scientist with over 4 years of UK public sector experience, following 6.5 years "
    "in semiconductor engineering at Samsung Electronics. Specialised in large-scale analytics, AI "
    "engineering, and healthcare workforce modeling. Proven track record of building LLM-powered applications in "
    "Python and PySpark, while leading reproducible, secure analytics engineering for the NHS workforce across England.",
    summary))

sec("EXPERIENCE")
entry("Data Scientist – NHS England (London, UK)", "Apr 2024 – Present", [
    f"For the {link('distribution of medical specialty training', 'https://www.hee.nhs.uk/our-work/doctors-training/addressing-health-inequalities-distribution-medical-specialty-training-programme')} programme, redesigned the CT1 "
    "training-place allocation methodology from a weighted multi-criteria model into a rule-based "
    "model in Python and Excel, with Tableau outputs that prioritised under-doctored deaneries during the 2024 "
    f"{link('British Medical Association (BMA)', 'https://www.bma.org.uk/about-us/about-the-bma/how-we-work/bma-governance')} resident doctors’ industrial action negotiations, and "
    f"again in 2026 after the {link('Government’s June 2026 offer', 'https://www.gov.uk/government/publications/government-offer-to-resident-doctors-june-2026/offer-to-bma-uk-resident-doctors-committee-june-2026-accessible-version')}.",
    "Data Scientist and Community Pharmacy modelling workstream lead for the 10-Year Workforce Plan (10YWP) modelling under NHS England (NHSE) Business Critical "
    "Model (BCM) governance: validating the model’s key assumptions in Python and PySpark, incorporating the UK "
    f"Government’s {link('10-Year Health Plan', 'https://www.gov.uk/government/publications/10-year-health-plan-for-england-fit-for-the-future')} (10YHP, Jul 2025) into workforce modelling, working with Department of Health "
    f"and Social Care (DHSC) and NHSE policy leads on the response to {link('National Audit Office (NAO) Recommendations', 'https://www.nao.org.uk/reports/nhs-englands-modelling-for-the-long-term-workforce-plan/')} "
    "1–5, and presenting model components to the External Scrutiny Panel.",
    "Manage the project’s dedicated Azure Data Lake Storage (ADLS Gen2) and Databricks clusters, coordinating with "
    "UDAL Data Engineers on secure environments; co-led the migration of legacy PySpark pipelines off deprecated DBFS "
    "onto Entra-secured Data Lake containers and coordinated Windows 11 migration testing to protect model continuity.",
    "Led the transition of legacy Excel workforce models into automated Databricks and Python pipelines with "
    "documented assumptions, strengthened data lineage and peer-reviewed Git version control; refactored the Python "
    "codebase to cut model runtime by around half and enable cross-functional teams to extend it.",
    "As Community Pharmacy modelling workstream lead, rebuilt the Excel-based demand and supply BCM in "
    "Python/PySpark and integrated it into the 10YWP Core Python Model (CPM), modelling automation, independent "
    "prescribing, contract-framework clinical services, self-care and vaccination skill-mix; secured formal Senior "
    "Responsible Owner (SRO) approval (Dec 2024) to retire the Excel model, and supported the national consultation that refreshed the "
    "baseline from 2021/22 to 2023/24.",
    "Designed an NLTK-based sentiment-analysis pipeline for the Reporting, Insights, Publications and Transparency "
    "(RIPT) programme and contributed to a paper on insights maturity for the CEO’s office and Board; applied NLP and "
    "sentiment analysis to meeting transcripts to assess staff views on organisational change and "
    "internal AI adoption.",
    "Conduct horizon scanning of emerging data and AI engineering practice, including exploratory research into "
    "AI-enabled gains in workforce productivity.",
    "Providing Databricks, Python and Git training and onboarding to analysts and new data scientists, promoting "
    "coding best practices across the modelling team.",
])
entry("Junior Data Scientist – Health Education England (London, UK)", "Jun 2022 – Mar 2024", [
    f"From Nov 2023, refreshed the model underpinning the {link('NHS Long Term Workforce Plan', 'https://www.england.nhs.uk/publication/nhs-long-term-workforce-plan/')} (LTWP).",
    "Maintained a pythonised geo-spatial analysis and produced Tableau dashboards analysing clinical placement "
    "capacity, workforce supply trends and geographic demand across 65 medical specialties for the HEE Board’s "
    "tariff-funding review, advising medical Deans on the distribution of specialty training posts and informing NHSE’s "
    "recommendations to the Office for Students on new dental school places.",
    "Supported R modelling to predict complex birth deliveries for maternity service planning, and collaborated "
    "with Data Engineering and Product teams using Jira/Agile.",
])
entry("Data Manager – UCL Great Ormond Street Institute of Child Health (London, UK)", "Apr 2022 – Jun 2022", [
    "Cleaned and transformed lab data for the GSK Sotrovimab Covid-19 study, and designed a MySQL server for "
    "secure data transfers.",
])
entry("Engineer – Samsung Electronics, Foundry Business (Gyeonggi-do, South Korea)", "Jul 2011 – Jan 2018", [
    "Operated Chemical Vapour Deposition (CVD) equipment in 24/7 high-volume 32/28nm and 14/10nm production and "
    "supported the ramp-up of a new 7/10nm line; set data-driven maintenance SOPs and part-replacement criteria from "
    "plasma process correlations, and derived optimal process conditions that reduced particles and improved yield.",
    "Owned equipment asset and standards management on the Equipment Engineering System (EES): built gas and "
    "chemical usage monitoring that cut unnecessary utility costs, configured thin-film process alarms and "
    "implemented Tool-to-Tool Matching (TTTM).",
])

sec("PROJECTS")
story.append(Paragraph("AI &amp; Machine Learning engineering:", sub))
for lbl, txt in [
    (link("Endo Loop:", "https://github.com/chaeyoonakim/endo-loop"), "Co-built a non-diagnostic, at-home pattern journal for endometriosis and chronic pelvic pain, "
     "combining voice or manual symptom logs with wearable signals in a deterministic, safety-guarded pattern "
     f"engine; placed 5th out of 75 entries at the {link('eMed and OpenAI Reimagine Health hackathon', 'https://luma.com/aiengine-zado')} (Jul 2026)."),
    (link("NoteGuard:", "https://github.com/chaeyoonakim/noteguard-agent"), "Built a trust layer for clinical AI: a LangGraph agent that de-identifies NHS "
     "clinical free-text before any model sees it, so an LLM can safely draft discharge summaries with a measured "
     f"residual-PII trust score; built at the {link('{Tech: Europe} London AI Hackathon', 'https://luma.com/londonhack')} (Jun 2026)."),
    (link("NHS Policy Navigator:", "https://github.com/chaeyoonakim/nhs-policy-navigator"), "Built an adaptive Retrieval-Augmented Generation pipeline over the 10YHP "
     f"at the {link('MongoDB Agentic Evolution Hackathon', 'https://cerebralvalley.ai/e/mongo-db-london-hackathon')} (May 2026); moved it to an NHS tenant on a free-tier "
     "design and presented the MVP to around 30 NHSE data, engineering and product colleagues (Jul 2026)."),
    (link("NHS Career Coach:", "https://github.com/nhsengland/hack-for-health-nov-2024-team-4"), f"Led a team of five at the {link('NHSE, Microsoft and Kainos Hack for Health', 'https://get.kainos.com/nhs-england-hack-for-health.html')} (Nov 2024), "
     "designing the prompt flow and Azure AI Foundry back end for a multilingual RAG chatbot over HEE careers "
     "content, with Azure Content Safety screening; placed 2nd out of 10 teams."),
    ("Other hackathons:", f"a {link('machine-learning solution for missed NHS appointments', 'https://chaeyoonakim.github.io/2026/10/04/predicting-missed-appointments-case-studies/')} at the "
     f"{link('Rewire the State hackathon with No. 10 Data Science (10DS)', 'https://luma.com/m0mp4xwy')} (Sep 2025) and OPEL prediction on the NHS Federated Data Platform (Palantir and KPMG, Nov 2024)."),
]:
    story.append(Paragraph(b(lbl, txt), bullet, bulletText="-"))
story.append(Paragraph("Talks:", sub))
for lbl, txt in [
    ("Europe-Korea Conference on Science and Technology (EKC) 2026, Toulouse:", f"peer-reviewed talk in the "
     f"{link('EI division programme', 'https://www.ekc2026.org/page/programme/stdivision/5')} (Jul 2026), “{link('From Guardrails to Governance: Teaching Reasoning About AI-Assisted Code in Safety-critical Contexts', 'https://www.linkedin.com/pulse/from-guardrails-governance-teaching-reasoning-ai-assisted-kim-kqwde/')}”, on an AI Engineering mentoring programme built on open NHS data."),
    ("NHS-R / NHS.pycom and HACA:", "“Enhancing Analytics: Move from Excel to Python” (Oct 2023); “Design a model "
     "for Community pharmacy workforce with open source data” (RPySOC, Nov 2025); oral presentation and LLM-agent "
     "poster on pharmacy open data at the Health and Care Analytics Conference (HACA) 2025."),
]:
    story.append(Paragraph(b(lbl, txt), bullet, bulletText="-"))
story.append(Paragraph("Research and publication:", sub))
story.append(Paragraph(
    "Kim, C. and Jiménez-Ruiz, E. (2022) "
    f"{link('CitySAT: a System for the Semantic Answer Type Prediction Task', 'https://ceur-ws.org/Vol-3119/paper8.pdf')}. "
    "CEUR Workshop Proceedings, Vol. 3119 (SMART 2021, ISWC Semantic Web Challenge), pp. 77–88. First author.",
    bullet, bulletText="-"))
story.append(Paragraph(
    "Developed R and Python conversion code for a textbook, "
    f"&lt;{link('Foundations of Programming, Statistics, and Machine Learning for Business Analytics', 'https://www.sagepub.com/shop/buy-a-book/foundations-of-programming-statistics-and-machine-learning-for-business-analytics-1-280517')}&gt; (published in Apr 2023), then co-authored a translated edition in Korean "
    "(published in Feb 2025).", bullet, bulletText="-"))

sec("EDUCATION")
entry("MSc Data Science (Distinction) – City St George’s, University of London (London, UK)",
      "Sep 2020 – Oct 2021", [
    "Ranked 1st on the global leaderboard of the International Semantic Web Conference (ISWC) 2021 SeMantic Answer "
    "Type prediction (SMART) Challenge with CitySAT: on CPU-only infrastructure, a two-stage Logistic Regression and Multi-Layer Perceptron system "
    "(selected after benchmarking against SVMs) over ~46,000 questions and ~760 DBpedia ontology classes; achieved "
    "98.4% accuracy and 84.2% NDCG@5 on the official test set, with an oral presentation and poster at ISWC 2021.",
])
entry("PGCert. Data Analytics – University of Sheffield (Sheffield, UK)", "Sep 2018 – Jul 2020", [])
entry("BSc Electronic Engineering – Kyungpook National University (Daegu, South Korea)", "Mar 2007 – Aug 2011", [])

sec("CERTIFICATIONS")
entry("Certified AI Ethicist (CAIE) – oxethica", "Apr 2026", [
    f"Certified by oxethica ({link('credential', 'https://www.virtualbadge.io/certificate-validator?credential=1e3d9a6e-545f-43de-b0e3-8bd943998155')}).",
])
entry("Oxford AI Ethics, Regulation and Compliance Programme – Saïd Business School, University of Oxford",
      "Mar 2026", [
    f"Completed with Distinction ({link('credential', 'https://certify.sbs.ox.ac.uk/22a357d7-9ddb-483c-bdf4-9cf8ed2d355f')}); published the reflective article "
    f"“{link('Stepping back from my technical day-to-day and into history, philosophy and regulation', 'https://www.sbs.ox.ac.uk/oxford-experience/blogs/chaeyoon-kim/stepping-back-my-technical-day-day-and-history-philosophy-and-regulation')}” "
    "on the Saïd Business School Oxford Experience blog.",
    "NHS-funded courses: Artificial Neural Networks, Machine Learning and Deep Thinking (NobleProg, 2026); NLP in R "
    "(University of Edinburgh, 2025); Business Analysis for Project Managers (QA, 2025).",
])

sec("MENTORING, OUTREACH AND COMMUNITY")
for lbl, txt in [
    ("Professional Mentor, City St George’s and University of Greenwich (2024 – 2026):",
     "a mentee on City’s Professional Mentoring Programme in 2022, then a mentor from Jan 2024, supporting interview "
     "preparation and data and AI careers; commended at City St George’s 2025 Professional Mentoring Awards and "
     f"featured in the alumni article “{link('A great mentor is both generous and curious', 'https://blogs.city.ac.uk/city-alumni/2025/10/28/celebrating-professional-mentoring-a-great-mentor-is-both-generous-and-curious/')}”; "
     "mentor on Greenwich’s NextGen AI Mentoring Programme (2026) and registered on the NHSE Coaching and Mentoring Hub."),
    ("AI Engineering training programme:", "designed and delivered a training programme for mentees from "
     "undergraduates to NHS analysts and clinicians, teaching reproducible software engineering and responsible AI "
     "on open NHS datasets; coached two mentees from first-time Git and Codex set-up to 5th of 75 entries with Endo Loop (Jul 2026)."),
    ("School outreach, Inspiring the Future (Oct 2023 – Jul 2026):", "11 career activities, 35 volunteering hours "
     "and 2,525 students reached across London schools, including a hands-on AI-safety demo of NoteGuard."),
    ("LangChain Ambassador (2025 – 2026):", "one of the programme’s earliest ambassadors in Europe; founded and led "
     f"the “{link('LangChain in London', 'https://luma.com/langchain-in-london')}” community (May 2025 – Mar 2026), hosting technical meetups and a community AI "
     "hackathon with partners including Microsoft, SurrealDB, loveholidays and Fetch.ai; collaborated with AI "
     "builder communities in the Americas and across Europe."),
    ("Conference and community organiser:", "volunteered at PyCon UK 2025, PyData London 2026 and other UK technology "
     f"conferences, planned or helped run meetups of 50 to 600+ attendees, and organised a {link('UK–Korea Global Health Forum', 'https://uk-korea-global-health-forum.lovable.app/')} conference with "
     f"researchers at the {link('London School of Hygiene &amp; Tropical Medicine', 'https://www.lshtm.ac.uk/')}."),
]:
    story.append(Paragraph(b(lbl, txt), bullet, bulletText="-"))

out = sys.argv[1] if len(sys.argv) > 1 else "cv/Chaeyoon_Kim_CV.pdf"
doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=M - 6, rightMargin=M - 6,
                        topMargin=M * 0.75 - 6, bottomMargin=M * 0.75 - 6,
                        title="Chaeyoon Kim - CV", author="Chaeyoon Kim")
doc.build(story)
