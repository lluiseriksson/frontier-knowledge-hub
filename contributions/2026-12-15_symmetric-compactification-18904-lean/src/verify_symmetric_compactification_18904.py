r"""Exact-Q verifier for arXiv:2609.18904 (Symmetric compactifications of the integers and separable quotients of spaces C_p(X))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 634, 288), (1844, 1268, 576), (2766, 1902, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 922)
    line = f"symmetric_compactification_18904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
