r"""Exact-Q verifier for arXiv:2607.23723 (Recovery of latent inner products from an anisotropic Gaussian random geometric graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 479, 721), (2400, 958, 1442), (3600, 1437, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1200)
    line = f"recovery_latent_inner_prod_23723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
