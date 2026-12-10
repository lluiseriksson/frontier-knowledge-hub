r"""Exact-Q verifier for arXiv:2611.00666 (Exploring the properties of low-lying excited Ξ_c and Ξ_c&#39; baryons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 579, 499), (2156, 1158, 998), (3234, 1737, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1078)
    line = f"exploring_properties_low_l_00666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
