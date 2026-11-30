"""Builds docs/Function_Library.md from the real source code (signatures, docstrings, raised errors).

Usage (from the project folder):  python tools/generate_function_docs.py
"""

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULES = ["validation", "records", "marks", "attendance", "reports", "storage", "sample_data", "menu", "errors", "config"]


def raised(func):
    names = set()
    for node in ast.walk(func):
        if isinstance(node, ast.Raise) and node.exc is not None:
            target = node.exc.func if isinstance(node.exc, ast.Call) else node.exc
            if isinstance(target, ast.Name):
                names.add(target.id)
    return ", ".join(sorted(names)) or "-"


def main():
    out = ["# Function Library", "",
           "**Student:** Sahil Bhakare | **PRN:** 2126UDSM1037", "",
           "Generated from the source code by `python tools/generate_function_docs.py`: signatures and descriptions "
           "come from the functions' own docstrings. \"Raises\" lists errors raised directly in the function body "
           "(errors raised by functions it calls are not repeated).", ""]
    for name in MODULES:
        tree = ast.parse((ROOT / "src" / f"{name}.py").read_text(encoding="utf-8"))
        doc = (ast.get_docstring(tree) or "").splitlines()
        funcs = [n for n in tree.body if isinstance(n, ast.FunctionDef)
                 and not n.name.startswith(("_", "action_"))]
        classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
        out += [f"## `src/{name}.py`", "", doc[0] if doc else "", ""]
        if classes:
            out += ["| Exception | Meaning |", "| --- | --- |"]
            for c in classes:
                out.append(f"| `{c.name}` ({', '.join(ast.unparse(b) for b in c.bases)}) | {(ast.get_docstring(c) or '').splitlines()[0]} |")
            out.append("")
        if funcs:
            out += ["| Function | What it does | Raises |", "| --- | --- | --- |"]
            for f in funcs:
                sig = f"{f.name}({ast.unparse(f.args)})"
                desc = (ast.get_docstring(f) or "").splitlines()
                out.append(f"| `{sig}` | {desc[0].replace('|', '/') if desc else ''} | {raised(f)} |")
            out.append("")
        if name == "menu":
            out += ["The `action_*` functions are the menu handlers; each one reads the user's input, calls the functions above "
                    "and prints the result. Errors from `errors.py` are caught in `run()`.", ""]
    (ROOT / "docs" / "Function_Library.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("docs/Function_Library.md written")


if __name__ == "__main__":
    main()
