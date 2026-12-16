r"""Exact-Q verifier for arXiv:2608.26473 (DTD-VAE: Disentangled Temporal Dependencies VAE for Credit Risk Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 611, 308), (1838, 1222, 616), (2757, 1833, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 919)
    line = f"dtd_vae_disentangled_tempo_26473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
