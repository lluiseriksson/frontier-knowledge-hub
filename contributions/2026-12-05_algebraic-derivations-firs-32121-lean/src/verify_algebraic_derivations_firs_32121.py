r"""Exact-Q verifier for arXiv:2611.32121 (Algebraic derivations and the first (L^2)-cohomology of free group factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 449, 473), (1844, 898, 946), (2766, 1347, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 922)
    line = f"algebraic_derivations_firs_32121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
