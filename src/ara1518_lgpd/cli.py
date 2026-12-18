
"""CLI: demo | build <file.json> | grafico [path] | serve | --version [--lang en|pt|es]."""
from __future__ import annotations

import json
import sys

from .core import analyze, demo, grafico_svg
from .server import serve

DISCLAIMERS = {
    "en": "Educational letter builder only — not legal advice, not a law firm and not a substitute for a lawyer or the official regulator (e.g. ANPD in Brazil). Review the letter, never send sensitive documents beyond what is strictly needed to prove identity, and verify current rights and deadlines in official sources.",
    "pt": "Apenas montador educacional de cartas — não é aconselhamento jurídico, não é escritório de advocacia e não substitui advogado nem o órgão oficial (ex.: ANPD no Brasil). Revise a carta, nunca envie documentos sensíveis além do estritamente necessário para provar identidade e confirme direitos e prazos atuais em fontes oficiais.",
    "es": "Solo un armador educativo de cartas: no es asesoramiento legal, no es un bufete ni sustituye a un abogado o al regulador oficial (p. ej. la ANPD en Brasil). Revisa la carta, nunca envíes documentos sensibles más allá de lo estrictamente necesario para probar identidad y verifica derechos y plazos actuales en fuentes oficiales.",
}


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args):
            lang = args[i + 1]
    disclaimer = DISCLAIMERS.get(lang, DISCLAIMERS["en"])
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "-V", "version"):
            print("ara1518 1.0.0")
        elif cmd == "demo":
            print(json.dumps(demo(), ensure_ascii=False, indent=2))
            print("\n" + disclaimer)
        elif cmd == "build":
            if len(args) < 2:
                print("usage: ara1518 build <file.json>", file=sys.stderr)
                return 1
            with open(args[1], encoding="utf-8") as fh:
                payload = json.load(fh)
            print(json.dumps(analyze(payload), ensure_ascii=False, indent=2))
            print("\n" + disclaimer)
        elif cmd == "grafico":
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(grafico_svg())
                print("wrote", args[1])
            else:
                sys.stdout.write(grafico_svg())
        elif cmd == "serve":
            serve()
        else:
            print("usage: ara1518 [demo|build <file.json>|grafico [path]|serve|--version] [--lang en|pt|es]", file=sys.stderr)
            return 1
    except (ValueError, OSError) as exc:
        print("error:", exc, file=sys.stderr)
        return 1
    return 0
