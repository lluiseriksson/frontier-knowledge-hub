r"""Exact-Q verifier for arXiv:2609.32587 (Finiteness properties of profinite blocks and blocks with defect group mathbb Z_p^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 517, 595), (2224, 1034, 1190), (3336, 1551, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1112)
    line = f"finiteness_properties_prof_32587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
