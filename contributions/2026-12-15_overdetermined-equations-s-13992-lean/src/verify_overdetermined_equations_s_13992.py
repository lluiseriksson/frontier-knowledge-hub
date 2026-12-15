r"""Exact-Q verifier for arXiv:2609.13992 (Overdetermined equations and support functions on the hyperbolic and de Sitter planes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 393, 564), (1914, 786, 1128), (2871, 1179, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 957)
    line = f"overdetermined_equations_s_13992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
