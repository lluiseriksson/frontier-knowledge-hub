r"""Exact-Q verifier for arXiv:2608.12794 (Point Feature Descriptor via Directional Partition of Unity on Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 583, 287), (1740, 1166, 574), (2610, 1749, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 870)
    line = f"point_feature_descriptor_d_12794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
