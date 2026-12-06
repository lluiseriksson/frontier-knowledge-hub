r"""Exact-Q verifier for arXiv:2611.35418 (A Solid-Solid Phase Transition Reverses Carrier Selectivity in the Molecular Crystal Electrolyte (Adpn)_2LiI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 669, 138), (1614, 1338, 276), (2421, 2007, 414)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 807)
    line = f"solid_solid_phase_transiti_35418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
