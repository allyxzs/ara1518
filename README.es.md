<p align="center"><img src="assets/demo.gif" alt="ARA 1518 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1518 logo" width="120"></p>

# ARA 1518 — LGPD Request Builder

**Sella una carta clara de solicitud del titular de datos en minutos.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1518/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1518 arma una carta de solicitud del titular de datos (acceso, eliminación, corrección, portabilidad o información) en inglés, portugués o español al estilo LGPD/GDPR, con control de completitud, lista de adjuntos y el plazo simplificado de respuesta.

- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión
- Gráfico SVG generado por el propio código (diff byte a byte en `make check`)
- Cero dependencias, solo biblioteca estándar
- UI: request letter stamp (accent #2dd4bf), dark glass dashboard

## Interfaz

![ARA 1518](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1518 demo
./bin/ara1518 build exemplo/request.json
./bin/ara1518 grafico assets/grafico.svg
./bin/ara1518 serve   # http://127.0.0.1:15180
make check
```

## Demo determinista (salida real)

```text
{
  "agent": "ara1518",
  "reference_date": "2026-12-18",
  "headline": "100%",
  "request_type": "access",
  "jurisdiction": "BR",
  "language": "en",
  "deadline_days": 15,
  "completeness_pct": 100,
  "missing_fields": [],
  "ready_to_send": true,
  "letter": "Subject: Data subject request — confirmation of processing and access to my personal data\n\nDear Shop Example Ltda. privacy team,\n\nI, Maria Example, exercising my rights as a data subject, request: confirmation of processing and access to my personal data.\nData categories involved: purchase history, contact data.\n\nPlease confirm receipt of this request and respond within the applicable legal deadline\n(simplified planning reference used here: 15 days, jurisdiction BR).\nIf identity verification is needed, please tell me the minimum information required and a secure channel for sending it.\nIf any part of this request cannot be fulfilled, please explain the legal basis in writing.\n\nThank you,\nMaria Example\n",
  "checklist": [
    {
      "key": "review_letter",
      "text": "Review the letter and fill every placeholder before sending"
    },
    {
      "key": "identity_minimum",
      "text": "Send only the minimum identity proof requested, via a secure channel"
    },
    {
      "key": "keep_copy",
      "text": "Keep a dated copy of the request and the sending receipt"
    },
    {
      "key": "note_deadline",
      "text": "Note the response deadline in your calendar/notebook"
    },
    {
      "key": "escalate_official",
      "text": "If ignored, escalate to the official regulator (e.g. ANPD in Brazil)"
    }
  ],
  "stats": [
    {
      "key": "stat1",
      "value": "100%"
    },
    {
      "key": "stat2",
      "value": "15"
    },
    {
      "key": "stat3",
      "value": "2"
…
```

## Ejemplo de entrada

[`exemplo/request.json`](exemplo/request.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

```json
{
  "full_name": "Maria Example",
  "company": "Shop Example Ltda.",
  "request_type": "access",
  "data_categories": [
    "purchase history",
    "contact data"
  ],
  "jurisdiction": "BR",
  "language": "en"
}
```

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1518","porta":15180}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/build` | main analysis (JSON body like the example) |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1:15180`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos — lee esto

Solo un armador educativo de cartas: no es asesoramiento legal, no es un bufete ni sustituye a un abogado o al regulador oficial (p. ej. la ANPD en Brasil). Revisa la carta, nunca envíes documentos sensibles más allá de lo estrictamente necesario para probar identidad y verifica derechos y plazos actuales en fuentes oficiales.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
