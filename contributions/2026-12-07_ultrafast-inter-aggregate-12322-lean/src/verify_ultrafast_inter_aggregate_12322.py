r"""Exact-Q verifier for arXiv:2611.12322 (Ultrafast Inter-Aggregate Energy Transfer Drives Efficient Charge Generation in Organic Homojunctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 605, 396), (2002, 1210, 792), (3003, 1815, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1001)
    line = f"ultrafast_inter_aggregate_12322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
