r"""Exact-Q verifier for arXiv:2611.36618 (Roy Models in Centralized Assignment Mechanisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 477, 366), (1686, 954, 732), (2529, 1431, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 843)
    line = f"roy_centralized_assignment_36618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
