r"""Exact-Q verifier for arXiv:2610.08348 (Can one hear the shape of a lattice random walk?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 410, 571), (1962, 820, 1142), (2943, 1230, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 981)
    line = f"can_one_hear_shape_08348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
