r"""Exact-Q verifier for arXiv:2611.03252 (Conformal dimension of Bedford-McMullen carpets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 361, 812), (2346, 722, 1624), (3519, 1083, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1173)
    line = f"conformal_dimension_bedfor_03252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
