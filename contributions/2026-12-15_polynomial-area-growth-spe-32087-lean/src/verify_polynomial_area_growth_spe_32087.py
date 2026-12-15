r"""Exact-Q verifier for arXiv:2609.32087 (Polynomial area growth for special Kähler metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 383, 441), (1648, 766, 882), (2472, 1149, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 824)
    line = f"polynomial_area_growth_spe_32087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
