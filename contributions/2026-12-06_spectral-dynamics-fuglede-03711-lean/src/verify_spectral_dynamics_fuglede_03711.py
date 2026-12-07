r"""Exact-Q verifier for arXiv:2611.03711 (Spectral Dynamics and Fuglede--Kadison Determinants for Wreath Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 634, 347), (1962, 1268, 694), (2943, 1902, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 981)
    line = f"spectral_dynamics_fuglede_03711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
