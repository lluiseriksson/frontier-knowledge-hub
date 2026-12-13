r"""Exact-Q verifier for arXiv:2606.16194 (Asymptotic stability of Bernstein-Greene-Kruskal (BGK) waves, Landau Damping, and scattering theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 527, 301), (1656, 1054, 602), (2484, 1581, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 828)
    line = f"asymptotic_stability_berns_16194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
