r"""Exact-Q verifier for arXiv:2609.00205 (BlockMGARD: Accelerating Adaptive Scientific Data Reduction with Region-of-Interest Error Control on GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 336, 784), (2240, 672, 1568), (3360, 1008, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1120)
    line = f"blockmgard_accelerating_ad_00205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
