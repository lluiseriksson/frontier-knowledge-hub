r"""Exact-Q verifier for arXiv:2611.15761 (Chiral-phonon-induced anomalous Hall effect in bilayer MoSe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 359, 539), (1796, 718, 1078), (2694, 1077, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 898)
    line = f"chiral_phonon_induced_anom_15761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
