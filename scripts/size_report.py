"""size_report.py - long functions, to pick refactoring targets and track them."""
import ast
import sys

def long_functions(source, limit=40):
    out = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            size = node.end_lineno - node.lineno + 1
            if size > limit:
                out.append((node.name, size))
    return sorted(out, key=lambda x: -x[1])

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(long_functions(f.read()))
