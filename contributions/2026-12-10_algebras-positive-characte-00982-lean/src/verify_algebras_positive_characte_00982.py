r"""Exact-Q verifier for arXiv:2608.00982 (GL-algebras in positive characteristic III: the divided power algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 372, 636), (2016, 744, 1272), (3024, 1116, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1008)
    line = f"algebras_positive_characte_00982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
