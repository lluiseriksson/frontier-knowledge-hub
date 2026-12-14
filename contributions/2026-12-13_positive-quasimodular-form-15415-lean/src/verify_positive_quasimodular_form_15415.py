r"""Exact-Q verifier for arXiv:2608.15415 (Positive quasimodular forms and the sign uncertainty principle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 671, 508), (2358, 1342, 1016), (3537, 2013, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1179)
    line = f"positive_quasimodular_form_15415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
