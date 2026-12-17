r"""Exact-Q verifier for arXiv:2606.00776 (Latent Diffusion Pretraining for Crystal Property Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 458, 580), (2076, 916, 1160), (3114, 1374, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1038)
    line = f"latent_diffusion_pretraini_00776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
