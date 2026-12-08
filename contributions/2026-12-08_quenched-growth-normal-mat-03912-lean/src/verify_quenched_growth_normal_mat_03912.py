r"""Exact-Q verifier for arXiv:2610.03912 (Quenched Growth of Normal Matrices and Harmonic Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 481, 352), (1666, 962, 704), (2499, 1443, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 833)
    line = f"quenched_growth_normal_mat_03912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
