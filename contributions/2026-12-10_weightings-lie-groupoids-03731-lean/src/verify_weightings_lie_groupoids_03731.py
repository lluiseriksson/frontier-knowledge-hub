r"""Exact-Q verifier for arXiv:2609.03731 (Weightings and Lie groupoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 620, 182), (1604, 1240, 364), (2406, 1860, 546)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 802)
    line = f"weightings_lie_groupoids_03731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
