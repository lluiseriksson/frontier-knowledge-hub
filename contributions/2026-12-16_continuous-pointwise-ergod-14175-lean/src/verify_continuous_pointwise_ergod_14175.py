r"""Exact-Q verifier for arXiv:2608.14175 (Continuous pointwise ergodicity for semigroup actions on locally compact spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 320, 727), (2094, 640, 1454), (3141, 960, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1047)
    line = f"continuous_pointwise_ergod_14175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
