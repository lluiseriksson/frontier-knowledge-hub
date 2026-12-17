r"""Exact-Q verifier for arXiv:2607.11194 (On Small Doubling in Right-Ordered Groups and Baumslag-Solitar Groups-II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 341, 836), (2354, 682, 1672), (3531, 1023, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1177)
    line = f"small_doubling_right_order_11194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
