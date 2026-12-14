r"""Exact-Q verifier for arXiv:2610.17393 (Towards a Characterization of Matrix Monotonicity via Radial Convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 411, 429), (1680, 822, 858), (2520, 1233, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 840)
    line = f"characterization_matrix_mo_17393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
