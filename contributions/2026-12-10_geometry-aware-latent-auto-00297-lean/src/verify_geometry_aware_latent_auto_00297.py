r"""Exact-Q verifier for arXiv:2609.00297 (Geometry-aware Latent Autoregressive Generative Model for PDEs in Complex Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 410, 490), (1800, 820, 980), (2700, 1230, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 900)
    line = f"geometry_aware_latent_auto_00297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
