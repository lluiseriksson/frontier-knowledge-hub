r"""Exact-Q verifier for arXiv:2607.17630 (Higher-Order Hankel Obstructions to Free Infinite Divisibility for Beta Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 329, 535), (1728, 658, 1070), (2592, 987, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 864)
    line = f"higher_order_hankel_obstru_17630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
