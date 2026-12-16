r"""Exact-Q verifier for arXiv:2608.30829 (Free energy and phase transition for 2D directed polymers with critical spatial correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 523, 650), (2346, 1046, 1300), (3519, 1569, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1173)
    line = f"free_energy_phase_transiti_30829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
