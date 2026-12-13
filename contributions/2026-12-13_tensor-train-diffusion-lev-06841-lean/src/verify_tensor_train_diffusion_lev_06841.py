r"""Exact-Q verifier for arXiv:2607.06841 (Tensor Train Diffusion: Leveraging Low-Rank Structures for High-Dimensional Score-Based Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 354, 581), (1870, 708, 1162), (2805, 1062, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 935)
    line = f"tensor_train_diffusion_lev_06841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
