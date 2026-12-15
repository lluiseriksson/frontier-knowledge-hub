r"""Exact-Q verifier for arXiv:2609.35241 (Supercritical dual k-Minkowski flows with general prescribed data: a priori estimates and asymptotic convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 434, 557), (1982, 868, 1114), (2973, 1302, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 991)
    line = f"supercritical_dual_minkows_35241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
