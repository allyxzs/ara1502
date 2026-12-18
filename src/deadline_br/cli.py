"""CLI: demo | deadline <file.json> | grafico [out] | serve | --version [--lang en|pt|es]"""
import argparse, json, sys
from .core import analyze, chart_svg, demo_result, result_text
from .server import serve


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1502 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1502")
    ap.add_argument("cmd", nargs="?", default="demo", choices=["demo", "deadline", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            print(result_text(demo_result(), a.lang), end="")
        elif a.cmd == "deadline":
            if not a.arg:
                print("usage: ara1502 deadline exemplo/prazo.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                print(result_text(analyze(json.load(f)), a.lang), end="")
        elif a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif a.cmd == "serve":
            serve()
    except (ValueError, OSError) as e:
        print(str(e), file=sys.stderr)
        return 1
    return 0
