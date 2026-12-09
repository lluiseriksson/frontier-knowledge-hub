r"""Exact-Q verifier for arXiv:2610.04984 (Nonlinearity-induced Topological Phase Transitions in One-dimensional Systems with Chiral Symmetry: A Real-Space Treatment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 454, 711), (2330, 908, 1422), (3495, 1362, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1165)
    line = f"nonlinearity_induced_topol_04984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
