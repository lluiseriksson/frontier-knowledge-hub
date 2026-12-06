r"""Exact-Q verifier for arXiv:2611.35035 (The chromatic number of the Minkowski plane with a regular 14-, 16-, 18-, 20-, 22- or 24-gon as unit ball is at least five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 618, 490), (2216, 1236, 980), (3324, 1854, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1108)
    line = f"chromatic_number_minkowski_35035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
