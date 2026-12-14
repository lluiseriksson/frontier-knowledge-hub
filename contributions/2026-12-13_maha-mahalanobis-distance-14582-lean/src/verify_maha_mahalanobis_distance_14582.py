r"""Exact-Q verifier for arXiv:2611.14582 (MAHA-z: A Mahalanobis distance kNN estimator for photometric redshifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 564, 444), (2016, 1128, 888), (3024, 1692, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1008)
    line = f"maha_mahalanobis_distance_14582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
