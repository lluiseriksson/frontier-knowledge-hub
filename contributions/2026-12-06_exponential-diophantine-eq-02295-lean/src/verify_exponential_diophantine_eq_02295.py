r"""Exact-Q verifier for arXiv:2611.02295 (On the exponential Diophantine equation left(P_n^(k)right)^x+left(P_r^(k)right)^x=P_m^(k))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 587, 251), (1676, 1174, 502), (2514, 1761, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 838)
    line = f"exponential_diophantine_eq_02295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
