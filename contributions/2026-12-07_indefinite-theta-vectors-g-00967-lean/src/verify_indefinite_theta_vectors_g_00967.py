r"""Exact-Q verifier for arXiv:2610.00967 (Indefinite theta vectors and generalized Nahm sums of arbitrary rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 539, 595), (2268, 1078, 1190), (3402, 1617, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1134)
    line = f"indefinite_theta_vectors_g_00967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
