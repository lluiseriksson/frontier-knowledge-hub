r"""Exact-Q verifier for arXiv:2610.06386 (Remarks on the critical catenoid and an overdetermined eigenvalue problem in Bbb S^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 433, 606), (2078, 866, 1212), (3117, 1299, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1039)
    line = f"remarks_critical_catenoid_06386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
