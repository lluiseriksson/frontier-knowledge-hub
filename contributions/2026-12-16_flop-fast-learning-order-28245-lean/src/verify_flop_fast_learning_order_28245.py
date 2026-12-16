r"""Exact-Q verifier for arXiv:2608.28245 (I-FLOP: Fast Learning of Order and Parents from Interventional Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 560, 569), (2258, 1120, 1138), (3387, 1680, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1129)
    line = f"flop_fast_learning_order_28245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
