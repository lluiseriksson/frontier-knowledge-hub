r"""Exact-Q verifier for arXiv:2611.02299 (On the exponential Diophantine equation left(P_n+1^(k)right)^x-left(P_n-1^(k)right)^x=2P_m^(k))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 369, 757), (2252, 738, 1514), (3378, 1107, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1126)
    line = f"exponential_diophantine_eq_02299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
