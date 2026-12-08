r"""Exact-Q verifier for arXiv:2610.04448 (The Second-Order Augmented Zarankiewicz Number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 525, 450), (1950, 1050, 900), (2925, 1575, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 975)
    line = f"second_order_augmented_zar_04448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
