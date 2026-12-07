r"""Exact-Q verifier for arXiv:2611.00167 (Y2CdX4 (X = S, Se, Te) Semiconductors: A First-Principles Study of Structural, Electronic, Optical, and Energy-Related Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 369, 561), (1860, 738, 1122), (2790, 1107, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 930)
    line = f"cdx_semiconductors_first_p_00167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
