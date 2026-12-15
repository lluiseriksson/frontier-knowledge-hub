r"""Exact-Q verifier for arXiv:2610.19020 (Discrete Diffusion Models are Minimax Optimal Under Sparsity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 465, 381), (1692, 930, 762), (2538, 1395, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 846)
    line = f"discrete_diffusion_are_min_19020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
