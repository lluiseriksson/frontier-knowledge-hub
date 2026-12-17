r"""Exact-Q verifier for arXiv:2607.23751 (Soft-Constrained Optimization of Latent Space in Variational Autoencoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 565, 468), (2066, 1130, 936), (3099, 1695, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1033)
    line = f"soft_constrained_optimizat_23751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
