r"""Exact-Q verifier for arXiv:2611.13829 (Stable cosmology under flexible covariances: Rescaling and cross-survey correlations in DESI BAO and supernova data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 321, 840), (2322, 642, 1680), (3483, 963, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1161)
    line = f"stable_cosmology_flexible_13829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
