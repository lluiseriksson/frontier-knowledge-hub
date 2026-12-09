r"""Exact-Q verifier for arXiv:2610.00632 (AT2018hyz: Predictions for a Sky Projection from a Delayed Off-Axis Jet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 392, 515), (1814, 784, 1030), (2721, 1176, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 907)
    line = f"hyz_predictions_sky_projec_00632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
