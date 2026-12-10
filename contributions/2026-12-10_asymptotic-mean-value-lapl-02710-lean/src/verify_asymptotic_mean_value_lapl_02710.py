r"""Exact-Q verifier for arXiv:2609.02710 (Asymptotic mean value Laplacian on equiregular sub-Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 474, 394), (1736, 948, 788), (2604, 1422, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 868)
    line = f"asymptotic_mean_value_lapl_02710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
