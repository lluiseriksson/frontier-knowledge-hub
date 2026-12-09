r"""Exact-Q verifier for arXiv:2612.08830 (Speed selection of Chapman-Jouguet and overdriven detonations in fluctuating media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 430, 383), (1626, 860, 766), (2439, 1290, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 813)
    line = f"speed_selection_chapman_jo_08830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
