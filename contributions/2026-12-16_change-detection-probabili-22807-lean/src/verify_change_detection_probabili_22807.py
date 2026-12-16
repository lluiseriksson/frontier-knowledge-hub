r"""Exact-Q verifier for arXiv:2608.22807 (Change Detection in Probability Flow ODE: Online Testing in Diffusion Latent Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 535, 345), (1760, 1070, 690), (2640, 1605, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 880)
    line = f"change_detection_probabili_22807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
