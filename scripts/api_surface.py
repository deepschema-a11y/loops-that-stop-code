"""api_surface.py - public functions and classes in a Python module."""
import ast
import sys

def surface(source):
    tree = ast.parse(source)
    out = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if not node.name.startswith("_"):
                args = ([a.arg for a in node.args.args]
                        if hasattr(node, "args") else [])
                out.append(f"{node.name}({', '.join(args)})")
    return sorted(out)

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print("\n".join(surface(f.read())))
