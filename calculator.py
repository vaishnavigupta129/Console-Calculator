import ast, math, operator as op

# Safe math functions & operators
FUNCS = {'sin': math.sin, 'cos': math.cos, 'tan': math.tan, 'sqrt': math.sqrt, 'log': math.log, 'pi': math.pi, 'e': math.e}
OPS = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv, ast.Pow: op.pow, ast.USub: op.neg, ast.Mod: op.mod}

def eval_node(node):
    if isinstance(node, ast.Num): return node.n
    if isinstance(node, ast.Name): return FUNCS[node.id.lower()]
    if isinstance(node, ast.UnaryOp): return OPS[type(node.op)](eval_node(node.operand))
    if isinstance(node, ast.BinOp): return OPS[type(node.op)](eval_node(node.left), eval_node(node.right))
    if isinstance(node, ast.Call): return eval_node(node.func)(eval_node(node.args[0]))
    raise ValueError("Unsupported operation")

print("--- Advanced Console Calculator --- (Type 'q' to exit, 'ans' for last answer)")
last_ans = 0

while True:
    try:
        expr = input("\n>> ").strip()
        if expr.lower() in ('q', 'quit', 'exit'): break
        if not expr: continue
        
        # Substitute 'ans' with the previous calculation result
        expr_clean = expr.lower().replace('ans', str(last_ans)).replace('^', '**')
        
        # Parse and evaluate AST safely
        tree = ast.parse(expr_clean, mode='eval')
        last_ans = eval_node(tree.body)
        print(f"= {last_ans}")

    except ZeroDivisionError: print("Error: Division by zero!")
    except KeyError as e: print(f"Error: Unknown function or variable '{e.args[0]}'")
    except (SyntaxError, ValueError, TypeError): print("Error: Invalid expression or syntax!")
    except Exception as e: print(f"Error: {e}")