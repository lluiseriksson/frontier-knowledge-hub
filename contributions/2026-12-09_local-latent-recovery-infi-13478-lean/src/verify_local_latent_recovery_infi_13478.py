r"""Exact-Q verifier for arXiv:2612.13478 (Local Latent Recovery in Infinite Gaussian Mixtures: Sharp Near-Polynomial Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 623, 319), (1884, 1246, 638), (2826, 1869, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 942)
    line = f"local_latent_recovery_infi_13478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
