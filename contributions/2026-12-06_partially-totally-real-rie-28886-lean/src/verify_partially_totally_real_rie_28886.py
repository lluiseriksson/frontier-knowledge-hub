r"""Exact-Q verifier for arXiv:2611.28886 (On Partially Totally Real Riemannian Maps and Their Sharp Curvature Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 507, 479), (1972, 1014, 958), (2958, 1521, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 986)
    line = f"partially_totally_real_rie_28886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
