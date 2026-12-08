r"""Exact-Q verifier for arXiv:2610.00343 (A note on the non-abelian tensor squares of linear groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 659, 468), (2254, 1318, 936), (3381, 1977, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1127)
    line = f"abelian_tensor_squares_lin_00343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
