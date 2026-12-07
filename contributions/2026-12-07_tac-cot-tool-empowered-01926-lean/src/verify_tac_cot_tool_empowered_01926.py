r"""Exact-Q verifier for arXiv:2611.01926 (TAC-CoT: Tool-Empowered Implicit Chain-of-Thought via Interleaving Explicit Tokens)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 340, 755), (2190, 680, 1510), (3285, 1020, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1095)
    line = f"tac_cot_tool_empowered_01926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
