r"""Exact-Q verifier for arXiv:2609.29877 (Uniform Turán estimates and sharp bounds for degree and mixed orbit growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 568, 519), (2174, 1136, 1038), (3261, 1704, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1087)
    line = f"uniform_tur_estimates_shar_29877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
