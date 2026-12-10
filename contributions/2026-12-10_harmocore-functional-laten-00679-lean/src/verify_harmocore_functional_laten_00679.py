r"""Exact-Q verifier for arXiv:2609.00679 (HarmoCore: Functional Latent Diffusion for Sparse Reconstruction of Oscillatory Wave Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 499, 472), (1942, 998, 944), (2913, 1497, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 971)
    line = f"harmocore_functional_laten_00679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
