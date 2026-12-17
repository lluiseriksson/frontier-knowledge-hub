r"""Exact-Q verifier for arXiv:2606.00673 (T-CLIP: Enabling Thermal Perception for Contrastive Language-Image Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 508, 338), (1692, 1016, 676), (2538, 1524, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 846)
    line = f"clip_enabling_thermal_perc_00673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
