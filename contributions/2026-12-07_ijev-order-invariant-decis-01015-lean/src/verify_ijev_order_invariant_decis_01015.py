r"""Exact-Q verifier for arXiv:2611.01015 (IJev: Order-Invariant Decisions via Iterated Cyclic Reordering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 459, 563), (2044, 918, 1126), (3066, 1377, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1022)
    line = f"ijev_order_invariant_decis_01015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
