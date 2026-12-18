
"""ARA 1518 LGPD Request Builder — data-subject letters, stdlib only."""
from __future__ import annotations

REQUEST_TYPES = ("access", "deletion", "correction", "portability", "information")
# Simplified planning deadlines: LGPD-style 15 days (BR), GDPR-style 30 days (EU).
DEADLINES = {"BR": 15, "EU": 30}

RIGHT_PHRASES = {
    "en": {
        "access": "confirmation of processing and access to my personal data",
        "deletion": "deletion of my personal data processed with my consent",
        "correction": "correction of incomplete, inaccurate or outdated personal data",
        "portability": "portability of my personal data to another provider",
        "information": "information about the sharing of my personal data",
    },
    "pt": {
        "access": "confirmação do tratamento e acesso aos meus dados pessoais",
        "deletion": "eliminação dos meus dados pessoais tratados com meu consentimento",
        "correction": "correção de dados pessoais incompletos, inexatos ou desatualizados",
        "portability": "portabilidade dos meus dados pessoais a outro fornecedor",
        "information": "informação sobre o compartilhamento dos meus dados pessoais",
    },
    "es": {
        "access": "confirmación del tratamiento y acceso a mis datos personales",
        "deletion": "eliminación de mis datos personales tratados con mi consentimiento",
        "correction": "corrección de datos personales incompletos, inexactos o desactualizados",
        "portability": "portabilidad de mis datos personales a otro proveedor",
        "information": "información sobre el intercambio de mis datos personales",
    },
}

LETTER = {
    "en": """Subject: Data subject request — {right_phrase}

Dear {company} privacy team,

I, {full_name}, exercising my rights as a data subject, request: {right_phrase}.
Data categories involved: {categories}.

Please confirm receipt of this request and respond within the applicable legal deadline
(simplified planning reference used here: {deadline} days, jurisdiction {jurisdiction}).
If identity verification is needed, please tell me the minimum information required and a secure channel for sending it.
If any part of this request cannot be fulfilled, please explain the legal basis in writing.

Thank you,
{full_name}
""",
    "pt": """Assunto: Pedido do titular de dados — {right_phrase}

Prezada equipe de privacidade de {company},

Eu, {full_name}, no exercício dos meus direitos como titular de dados, solicito: {right_phrase}.
Categorias de dados envolvidas: {categories}.

Peço a confirmação do recebimento deste pedido e a resposta dentro do prazo legal aplicável
(referência simplificada de planejamento usada aqui: {deadline} dias, jurisdição {jurisdiction}).
Se for necessária verificação de identidade, informem o mínimo de informações exigido e um canal seguro de envio.
Se alguma parte deste pedido não puder ser atendida, expliquem a base legal por escrito.

Atenciosamente,
{full_name}
""",
    "es": """Asunto: Solicitud del titular de datos — {right_phrase}

Estimado equipo de privacidad de {company}:

Yo, {full_name}, en ejercicio de mis derechos como titular de datos, solicito: {right_phrase}.
Categorías de datos involucradas: {categories}.

Pido confirmación de recepción de esta solicitud y respuesta dentro del plazo legal aplicable
(referencia simplificada de planificación usada aquí: {deadline} días, jurisdicción {jurisdiction}).
Si se necesita verificar mi identidad, indiquen la información mínima requerida y un canal seguro de envío.
Si alguna parte de esta solicitud no puede atenderse, expliquen la base legal por escrito.

Atentamente,
{full_name}
""",
}

CHECKLIST = [
    ("review_letter", "Review the letter and fill every placeholder before sending"),
    ("identity_minimum", "Send only the minimum identity proof requested, via a secure channel"),
    ("keep_copy", "Keep a dated copy of the request and the sending receipt"),
    ("note_deadline", "Note the response deadline in your calendar/notebook"),
    ("escalate_official", "If ignored, escalate to the official regulator (e.g. ANPD in Brazil)"),
]

DEMO_INPUT = {
    "full_name": "Maria Example",
    "company": "Shop Example Ltda.",
    "request_type": "access",
    "data_categories": ["purchase history", "contact data"],
    "jurisdiction": "BR",
    "language": "en",
}


def analyze(data: dict) -> dict:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    request_type = data.get("request_type", "access")
    if request_type not in REQUEST_TYPES:
        raise ValueError(f"request_type must be one of {REQUEST_TYPES}")
    jurisdiction = data.get("jurisdiction", "BR")
    if jurisdiction not in DEADLINES:
        raise ValueError("jurisdiction must be BR or EU")
    language = data.get("language", "en")
    if language not in LETTER:
        raise ValueError("language must be en, pt or es")
    categories = data.get("data_categories") or []
    if not isinstance(categories, list) or not all(isinstance(c, str) for c in categories):
        raise ValueError("data_categories must be a list of strings")

    full_name = str(data.get("full_name") or "").strip()
    company = str(data.get("company") or "").strip()
    missing = []
    if not full_name:
        missing.append("full_name")
    if not company:
        missing.append("company")
    if not categories:
        missing.append("data_categories")
    fields_total = 3
    completeness = round((fields_total - len(missing)) / fields_total * 100)
    deadline = DEADLINES[jurisdiction]

    letter = LETTER[language].format(
        right_phrase=RIGHT_PHRASES[language][request_type],
        company=company or "[COMPANY]",
        full_name=full_name or "[FULL NAME]",
        categories=", ".join(categories) if categories else "[DATA CATEGORIES]",
        deadline=deadline,
        jurisdiction=jurisdiction,
    )
    rows = [
        {"title": key, "detail": text, "value": "☐"} for key, text in CHECKLIST
    ]
    return {
        "agent": "ara1518",
        "reference_date": "2026-12-18",
        "headline": f"{completeness}%",
        "request_type": request_type,
        "jurisdiction": jurisdiction,
        "language": language,
        "deadline_days": deadline,
        "completeness_pct": completeness,
        "missing_fields": missing,
        "ready_to_send": not missing,
        "letter": letter,
        "checklist": [{"key": k, "text": t} for k, t in CHECKLIST],
        "stats": [
            {"key": "stat1", "value": f"{completeness}%"},
            {"key": "stat2", "value": str(deadline)},
            {"key": "stat3", "value": str(len(categories))},
            {"key": "stat4", "value": str(len(CHECKLIST))},
        ],
        "rows": rows,
        "chart": [
            {"label": "completeness_pct", "value": completeness},
            {"label": "deadline_days", "value": deadline},
            {"label": "data_categories", "value": len(categories)},
            {"label": "checklist_items", "value": len(CHECKLIST)},
        ],
        "disclaimer": "Educational letter builder only — not legal advice. Review before sending; verify rights/deadlines in official sources.",
    }


def demo() -> dict:
    return analyze(dict(DEMO_INPUT))


def grafico_svg() -> str:
    items = demo()["chart"]
    top = max(1, max(c["value"] for c in items))
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 420" role="img">',
        '<rect width="900" height="420" rx="24" fill="#0a0f14"/>',
        '<text x="36" y="52" font-family="system-ui,sans-serif" font-size="26" font-weight="700" fill="#eef6f2">ARA 1518 — request readiness (demo)</text>',
    ]
    for i, c in enumerate(items):
        y = 92 + i * 62
        w = max(4.0, c["value"] / top * 520)
        out.append(f'<text x="36" y="{y + 22}" font-family="system-ui,sans-serif" font-size="17" fill="#a9bfb4">{c["label"]}</text>')
        out.append(f'<rect x="300" y="{y}" width="{w:.1f}" height="30" rx="15" fill="#2dd4bf"/>')
        out.append(f'<text x="{312 + w:.1f}" y="{y + 22}" font-family="system-ui,sans-serif" font-size="17" font-weight="700" fill="#2dd4bf">{c["value"]:.2f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
