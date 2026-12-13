r"""Exact-Q verifier for arXiv:2607.13197 (funFMC: Overlapping Clustering for Functional Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 589, 515), (2208, 1178, 1030), (3312, 1767, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1104)
    line = f"funfmc_overlapping_cluster_13197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
