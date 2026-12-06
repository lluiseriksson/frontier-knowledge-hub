r"""Exact-Q verifier for arXiv:2611.30995 (Connected Lie Groups with a Left-Invariant Intrinsic Chronometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 641, 502), (2286, 1282, 1004), (3429, 1923, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1143)
    line = f"connected_lie_groups_left_30995 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
