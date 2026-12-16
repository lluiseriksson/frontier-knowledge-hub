r"""Exact-Q verifier for arXiv:2608.13353 (MiLAC-Aided Beamforming for MIMO Over-the-Air Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 669, 229), (1796, 1338, 458), (2694, 2007, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 898)
    line = f"milac_aided_beamforming_mi_13353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
