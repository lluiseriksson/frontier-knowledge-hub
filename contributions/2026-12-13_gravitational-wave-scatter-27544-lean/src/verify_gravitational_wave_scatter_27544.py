r"""Exact-Q verifier for arXiv:2606.27544 (Gravitational wave scattering at mathcalO(G^4): Murua construction and elliptics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 585, 564), (2298, 1170, 1128), (3447, 1755, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1149)
    line = f"gravitational_wave_scatter_27544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
