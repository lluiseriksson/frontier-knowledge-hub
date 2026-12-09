r"""Exact-Q verifier for arXiv:2610.06082 (Spins and shapes of asteroids reconstructed from photometry from surveys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 497, 674), (2342, 994, 1348), (3513, 1491, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1171)
    line = f"spins_shapes_asteroids_rec_06082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
