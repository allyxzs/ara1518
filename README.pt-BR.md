<p align="center"><img src="assets/demo.gif" alt="ARA 1518 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1518 logo" width="120"></p>

# ARA 1518 — LGPD Request Builder

**Carimbe uma carta clara de pedido do titular de dados em minutos.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1518/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1518 monta uma carta de pedido do titular de dados (acesso, exclusão, correção, portabilidade ou informação) em inglês, português ou espanhol no estilo LGPD/GDPR, com conferência de completude, lista de anexos e o prazo simplificado de resposta.

- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline
- Gráfico SVG gerado pelo próprio código (diff byte a byte no `make check`)
- Zero dependências, só biblioteca padrão
- UI: request letter stamp (accent #2dd4bf), dark glass dashboard

## Interface

![ARA 1518](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1518 demo
./bin/ara1518 build exemplo/request.json
./bin/ara1518 grafico assets/grafico.svg
./bin/ara1518 serve   # http://127.0.0.1:15180
make check
```

## Demo determinística (saída real)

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

## Exemplo de entrada

[`exemplo/request.json`](exemplo/request.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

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

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1:15180`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos — leia isto

Apenas montador educacional de cartas — não é aconselhamento jurídico, não é escritório de advocacia e não substitui advogado nem o órgão oficial (ex.: ANPD no Brasil). Revise a carta, nunca envie documentos sensíveis além do estritamente necessário para provar identidade e confirme direitos e prazos atuais em fontes oficiais.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
