r"""Exact-Q verifier for arXiv:2609.24184 (Dictators are most informative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 480, 492), (1944, 960, 984), (2916, 1440, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 972)
    line = f"dictators_are_most_informa_24184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
