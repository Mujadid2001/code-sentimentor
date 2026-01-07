import ast
import re
from typing import List, Dict, Any

def analyze_code(code: str) -> List[Dict[str, Any]]:
    """
    Analyze the code for sentiment: anxious (nesting), aggressive (calculations), lazy (var names)
    Returns a list of dicts: [{'line': int, 'text': str, 'anxious': float, 'aggressive': float, 'lazy': float}]
    """
    lines = code.split('\n')
    analysis = []

    # Parse AST for better analysis
    try:
        tree = ast.parse(code)
        nesting_levels = get_nesting_levels(tree)
        var_lengths = get_variable_lengths(tree)
    except SyntaxError:
        nesting_levels = {}
        var_lengths = {}

    for i, line in enumerate(lines, 1):
        anxious = nesting_levels.get(i, 0)
        aggressive = get_calc_score(line)
        lazy = var_lengths.get(i, 0)
        analysis.append({
            'line': i,
            'text': line,
            'anxious': anxious,
            'aggressive': aggressive,
            'lazy': lazy
        })

    return analysis

def get_nesting_levels(tree: ast.AST) -> Dict[int, int]:
    """Calculate nesting levels per line using AST"""
    nesting = {}
    class NestingVisitor(ast.NodeVisitor):
        def __init__(self):
            self.current_depth = 0
            self.nesting = {}

        def visit_FunctionDef(self, node):
            self.nesting[node.lineno] = self.current_depth
            self.current_depth += 1
            self.generic_visit(node)
            self.current_depth -= 1

        def visit_If(self, node):
            self.nesting[node.lineno] = self.current_depth
            self.current_depth += 1
            self.generic_visit(node)
            self.current_depth -= 1

        def visit_For(self, node):
            self.nesting[node.lineno] = self.current_depth
            self.current_depth += 1
            self.generic_visit(node)
            self.current_depth -= 1

        def visit_While(self, node):
            self.nesting[node.lineno] = self.current_depth
            self.current_depth += 1
            self.generic_visit(node)
            self.current_depth -= 1

        def visit_With(self, node):
            self.nesting[node.lineno] = self.current_depth
            self.current_depth += 1
            self.generic_visit(node)
            self.current_depth -= 1

        def visit_Try(self, node):
            self.nesting[node.lineno] = self.current_depth
            self.current_depth += 1
            self.generic_visit(node)
            self.current_depth -= 1

    visitor = NestingVisitor()
    visitor.visit(tree)
    return visitor.nesting

def get_variable_lengths(tree: ast.AST) -> Dict[int, float]:
    """Get average variable name lengths per line"""
    var_lengths = {}
    class VarVisitor(ast.NodeVisitor):
        def __init__(self):
            self.vars_per_line = {}

        def visit_Name(self, node):
            if isinstance(node.ctx, ast.Store):
                line = node.lineno
                if line not in self.vars_per_line:
                    self.vars_per_line[line] = []
                self.vars_per_line[line].append(len(node.id))

        def visit_arg(self, node):
            line = node.lineno
            if line not in self.vars_per_line:
                self.vars_per_line[line] = []
            self.vars_per_line[line].append(len(node.arg))

    visitor = VarVisitor()
    visitor.visit(tree)
    for line, lengths in visitor.vars_per_line.items():
        if lengths:
            avg_len = sum(lengths) / len(lengths)
            # Lazy score: higher if avg_len is low
            var_lengths[line] = max(0, (10 - avg_len) * 2)
    return var_lengths

def get_calc_score(line: str) -> int:
    """Aggressive: count operators"""
    operators = re.findall(r'[+\-*/%=<>!&|^~]', line)
    return min(len(operators), 10)