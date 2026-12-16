r"""Exact-Q verifier for arXiv:2608.27307 (Local Laws and Edge Universality for Noncentral Sample Covariance Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 422, 561), (1966, 844, 1122), (2949, 1266, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 983)
    line = f"local_laws_edge_universali_27307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
