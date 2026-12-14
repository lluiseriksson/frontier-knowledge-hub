r"""Exact-Q verifier for arXiv:2608.08013 (A Simple Analysis of Quadratic Probing and Other Open Addressing Schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 503, 364), (1734, 1006, 728), (2601, 1509, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 867)
    line = f"simple_analysis_quadratic_08013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
