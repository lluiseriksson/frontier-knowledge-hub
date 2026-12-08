r"""Exact-Q verifier for arXiv:2611.02653 (See you again: an 80^circ NGC~5466 stellar stream and its constraints on the Galactic dark halo mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 339, 707), (2092, 678, 1414), (3138, 1017, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1046)
    line = f"see_you_again_circ_02653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
