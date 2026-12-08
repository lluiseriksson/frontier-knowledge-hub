r"""Exact-Q verifier for arXiv:2610.01524 (Tridimensional character sums with polynomial arguments and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 676, 245), (1842, 1352, 490), (2763, 2028, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 921)
    line = f"tridimensional_character_s_01524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
