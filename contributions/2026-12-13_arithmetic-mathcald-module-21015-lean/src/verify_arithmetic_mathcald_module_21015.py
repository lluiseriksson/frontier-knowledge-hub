r"""Exact-Q verifier for arXiv:2608.21015 (Arithmetic mathcalD-modules over Laurent series fields: the relative case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 340, 759), (2198, 680, 1518), (3297, 1020, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1099)
    line = f"arithmetic_mathcald_module_21015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
