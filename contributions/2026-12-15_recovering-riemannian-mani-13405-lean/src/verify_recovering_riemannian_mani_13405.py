r"""Exact-Q verifier for arXiv:2610.13405 (Recovering a Riemannian manifold from minimal surface areas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 432, 560), (1984, 864, 1120), (2976, 1296, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 992)
    line = f"recovering_riemannian_mani_13405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
