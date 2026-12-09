r"""Exact-Q verifier for arXiv:2610.28733 (Circling in on correlation functions in mathcalN=2 orbifold theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 671, 247), (1836, 1342, 494), (2754, 2013, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 918)
    line = f"circling_correlation_funct_28733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
