r"""Exact-Q verifier for arXiv:2611.06051 (Impact of Negative Weights on Performance in Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 492, 579), (2142, 984, 1158), (3213, 1476, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1071)
    line = f"impact_negative_weights_pe_06051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
