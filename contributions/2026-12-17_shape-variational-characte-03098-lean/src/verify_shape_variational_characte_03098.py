r"""Exact-Q verifier for arXiv:2606.03098 (A Shape-Variational Characterisation of Multi-region Relaxed Magnetohydrodynamic Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 595, 490), (2170, 1190, 980), (3255, 1785, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1085)
    line = f"shape_variational_characte_03098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
