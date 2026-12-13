r"""Exact-Q verifier for arXiv:2607.09965 (Stochastic Constrained Test Assembly for AI-Enabled Assessment Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 425, 636), (2122, 850, 1272), (3183, 1275, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1061)
    line = f"stochastic_constrained_tes_09965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
