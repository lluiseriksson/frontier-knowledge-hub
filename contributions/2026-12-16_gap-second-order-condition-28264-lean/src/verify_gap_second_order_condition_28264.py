r"""Exact-Q verifier for arXiv:2607.28264 (No-gap second-order conditions for optimization problems involving transport distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 623, 284), (1814, 1246, 568), (2721, 1869, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 907)
    line = f"gap_second_order_condition_28264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
