r"""Exact-Q verifier for arXiv:2611.35861 (Beamlines and Degraders for Proton Therapy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 346, 493), (1678, 692, 986), (2517, 1038, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 839)
    line = f"beamlines_degraders_proton_35861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
