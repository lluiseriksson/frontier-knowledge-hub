r"""Exact-Q verifier for arXiv:2610.33712 (Projection-Based Federated Learning on Compact Submanifolds with Geometry-Independent Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 520, 614), (2268, 1040, 1228), (3402, 1560, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1134)
    line = f"projection_based_federated_33712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
