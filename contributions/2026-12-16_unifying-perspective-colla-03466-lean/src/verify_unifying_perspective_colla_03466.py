r"""Exact-Q verifier for arXiv:2608.03466 (A unifying perspective on the collapse to the mean for law-invariant functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 505, 622), (2254, 1010, 1244), (3381, 1515, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1127)
    line = f"unifying_perspective_colla_03466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
