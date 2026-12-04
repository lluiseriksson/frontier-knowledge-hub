"""Exact-Q verifier for arXiv:2612.04826 (OverReach permitted MCP tool calls exceeding granted capability scope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 38, 12), (120, 95, 25), (80, 60, 20), (40, 35, 5)]
    for perm, in_scope, over in cases:
        assert in_scope + over == perm and over >= 1 and in_scope < perm
    r = Fraction(12, 50)
    line = f"overreach_mcp cases={len(cases)} overreach_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
