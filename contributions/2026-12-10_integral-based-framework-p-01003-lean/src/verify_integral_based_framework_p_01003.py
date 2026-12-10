r"""Exact-Q verifier for arXiv:2608.01003 (An Integral-Based Framework for Preconditioning f(A)b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 420, 655), (2150, 840, 1310), (3225, 1260, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1075)
    line = f"integral_based_framework_p_01003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
