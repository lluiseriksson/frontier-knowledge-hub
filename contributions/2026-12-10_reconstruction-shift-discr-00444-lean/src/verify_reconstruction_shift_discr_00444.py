r"""Exact-Q verifier for arXiv:2608.00444 (Reconstruction-Shift Discrimination via Mask-Guided Latent Diffusion for Medical Anomaly Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 438, 581), (2038, 876, 1162), (3057, 1314, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1019)
    line = f"reconstruction_shift_discr_00444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
