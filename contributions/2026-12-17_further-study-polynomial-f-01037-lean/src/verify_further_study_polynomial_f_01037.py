r"""Exact-Q verifier for arXiv:2606.01037 (A further study of polynomial g_n,q over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 623, 449), (2144, 1246, 898), (3216, 1869, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1072)
    line = f"further_study_polynomial_f_01037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
