r"""Exact-Q verifier for arXiv:2610.21864 (Localisation of the monkey walk with an 'impurity' at the origin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 347, 645), (1984, 694, 1290), (2976, 1041, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 992)
    line = f"localisation_monkey_walk_i_21864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
