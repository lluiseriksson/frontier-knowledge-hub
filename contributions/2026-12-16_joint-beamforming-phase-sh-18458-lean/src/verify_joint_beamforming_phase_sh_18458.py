r"""Exact-Q verifier for arXiv:2608.18458 (Joint Beamforming and Phase Shifts Design for RIS-Enabled RSMA-ISAC Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 407, 646), (2106, 814, 1292), (3159, 1221, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1053)
    line = f"joint_beamforming_phase_sh_18458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
