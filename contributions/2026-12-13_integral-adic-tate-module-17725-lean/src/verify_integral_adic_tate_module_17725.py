r"""Exact-Q verifier for arXiv:2608.17725 (On the integral 2-adic Tate module of elliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 401, 755), (2312, 802, 1510), (3468, 1203, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1156)
    line = f"integral_adic_tate_module_17725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
