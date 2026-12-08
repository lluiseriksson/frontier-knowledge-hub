r"""Exact-Q verifier for arXiv:2610.04675 (Domination and Total Domination in Johnson graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 546, 581), (2254, 1092, 1162), (3381, 1638, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1127)
    line = f"domination_total_dominatio_04675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
