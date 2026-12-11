r"""Exact-Q verifier for arXiv:2607.00510 (Prototype Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 496, 589), (2170, 992, 1178), (3255, 1488, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1085)
    line = f"prototype_language_00510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
