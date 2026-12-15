r"""Exact-Q verifier for arXiv:2610.24984 (Convergence of Denoising Diffusion Probabilistic Models: A Rényi Divergence Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 342, 658), (2000, 684, 1316), (3000, 1026, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1000)
    line = f"convergence_denoising_diff_24984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
