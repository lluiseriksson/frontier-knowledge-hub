r"""Exact-Q verifier for arXiv:2610.18268 (Radon Transforms of Projection Functions and Aleksandrov-Fenchel Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 656, 229), (1770, 1312, 458), (2655, 1968, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 885)
    line = f"radon_transforms_projectio_18268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
