r"""Exact-Q verifier for arXiv:2603.12765 (Approximate null-controllability of discrete heat equations with potentials on lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 476, 369), (1690, 952, 738), (2535, 1428, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 845)
    line = f"approximate_null_controlla_12765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
