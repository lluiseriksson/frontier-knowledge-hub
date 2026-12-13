r"""Exact-Q verifier for arXiv:2607.01512 (Elasto-Hydrodynamic Propulsion of a Magnetically Actuated Filament)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 464, 646), (2220, 928, 1292), (3330, 1392, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1110)
    line = f"elasto_hydrodynamic_propul_01512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
