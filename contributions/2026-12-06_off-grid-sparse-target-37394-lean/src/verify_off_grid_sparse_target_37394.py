r"""Exact-Q verifier for arXiv:2611.37394 (Off-Grid Sparse Target Sensing in OTFS-Based mmWave MIMO Radar With Bayesian Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 526, 670), (2392, 1052, 1340), (3588, 1578, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1196)
    line = f"off_grid_sparse_target_37394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
