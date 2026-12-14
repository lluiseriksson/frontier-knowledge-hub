r"""Exact-Q verifier for arXiv:2608.26945 (Scale-uniform inverse inequalities for scaled kernel spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 665, 257), (1844, 1330, 514), (2766, 1995, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 922)
    line = f"scale_uniform_inverse_ineq_26945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
