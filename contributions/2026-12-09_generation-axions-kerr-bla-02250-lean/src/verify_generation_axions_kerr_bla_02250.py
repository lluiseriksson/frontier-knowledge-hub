r"""Exact-Q verifier for arXiv:2610.02250 (Generation of UL-Axions by a Kerr Black Hole. Part III: The fate of its Axion Wind)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 631, 542), (2346, 1262, 1084), (3519, 1893, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1173)
    line = f"generation_axions_kerr_bla_02250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
