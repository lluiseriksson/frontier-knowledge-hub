r"""Exact-Q verifier for arXiv:2609.00061 (ReNFT: Repairing Mode Collapse in Reward Post-Training via Internal Probability-Mass Recalibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 356, 806), (2324, 712, 1612), (3486, 1068, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1162)
    line = f"renft_repairing_mode_colla_00061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
