"""log_messages.py - log message strings before and after a cleanup."""
import ast

def messages(source):
    found = set()
    for node in ast.walk(ast.parse(source)):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr in ("info", "warning", "error", "exception")
                and node.args and isinstance(node.args[0], ast.Constant)):
            found.add(node.args[0].value)
    return found

if __name__ == "__main__":
    old = messages('log.error("payment failed")\nlog.info("start")')
    new = messages('log.info("start")')
    print(sorted(old - new))
