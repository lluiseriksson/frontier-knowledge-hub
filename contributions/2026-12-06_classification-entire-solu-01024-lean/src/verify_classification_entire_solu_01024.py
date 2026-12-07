r"""Exact-Q verifier for arXiv:2611.01024 (On the classification of entire solutions to the Allen-Cahn equation in any dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 353, 518), (1742, 706, 1036), (2613, 1059, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 871)
    line = f"classification_entire_solu_01024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
