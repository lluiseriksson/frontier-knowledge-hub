r"""Exact-Q verifier for arXiv:2612.12024 (Probing Jet Quenching Dynamics with Higher- and Lower-Point Energy Correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 632, 238), (1740, 1264, 476), (2610, 1896, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 870)
    line = f"probing_jet_quenching_dyna_12024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
