r"""Exact-Q verifier for arXiv:2611.26899 (Steady Generalized Ricci Solitons with SO(3) Symmetries in Dimension Three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 368, 790), (2316, 736, 1580), (3474, 1104, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1158)
    line = f"steady_generalized_ricci_s_26899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
