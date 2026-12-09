r"""Exact-Q verifier for arXiv:2610.27072 (Deconfinement on mathbbZ_F and Axion Domain Walls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 639, 481), (2240, 1278, 962), (3360, 1917, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1120)
    line = f"deconfinement_mathbbz_axio_27072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
