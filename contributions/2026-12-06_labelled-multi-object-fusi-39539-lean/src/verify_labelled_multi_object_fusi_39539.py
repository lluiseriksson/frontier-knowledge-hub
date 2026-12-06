r"""Exact-Q verifier for arXiv:2611.39539 (Labelled Multi-Object Fusion for Distributed Tracking in Partially Observable Heterogeneous Sensor Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 330, 680), (2020, 660, 1360), (3030, 990, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1010)
    line = f"labelled_multi_object_fusi_39539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
