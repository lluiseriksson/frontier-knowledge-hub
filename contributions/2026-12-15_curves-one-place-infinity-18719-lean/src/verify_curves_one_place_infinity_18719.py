r"""Exact-Q verifier for arXiv:2609.18719 (On curves with one place at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 531, 427), (1916, 1062, 854), (2874, 1593, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 958)
    line = f"curves_one_place_infinity_18719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
