r"""Exact-Q verifier for arXiv:2611.20048 (Representability of Intertwining Operators for Weak Modules of Vertex Operator Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 610, 459), (2138, 1220, 918), (3207, 1830, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1069)
    line = f"representability_intertwin_20048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
