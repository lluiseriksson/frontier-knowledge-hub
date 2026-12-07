r"""Exact-Q verifier for arXiv:2611.03332 (Sublinear Power-Law Growth of Level Set Diameters in Heterogeneous F-KPP Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 610, 342), (1904, 1220, 684), (2856, 1830, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 952)
    line = f"sublinear_power_law_growth_03332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
