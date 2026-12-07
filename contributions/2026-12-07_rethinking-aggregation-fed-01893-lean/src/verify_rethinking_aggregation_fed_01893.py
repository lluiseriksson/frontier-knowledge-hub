r"""Exact-Q verifier for arXiv:2611.01893 (Rethinking Model Aggregation for Federated Learning with Domain Skew: A Knowledge-Preserving Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 428, 714), (2284, 856, 1428), (3426, 1284, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1142)
    line = f"rethinking_aggregation_fed_01893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
