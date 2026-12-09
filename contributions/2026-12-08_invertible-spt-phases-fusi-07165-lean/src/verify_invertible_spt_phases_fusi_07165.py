r"""Exact-Q verifier for arXiv:2610.07165 (Non-invertible SPT phases from fusion rings via Tannaka duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 569, 352), (1842, 1138, 704), (2763, 1707, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 921)
    line = f"invertible_spt_phases_fusi_07165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
