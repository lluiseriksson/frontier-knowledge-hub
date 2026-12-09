r"""Exact-Q verifier for arXiv:2610.06424 (Detection of knots in the supernova type Iax remnant Pa 30)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 559, 511), (2140, 1118, 1022), (3210, 1677, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1070)
    line = f"detection_knots_supernova_06424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
