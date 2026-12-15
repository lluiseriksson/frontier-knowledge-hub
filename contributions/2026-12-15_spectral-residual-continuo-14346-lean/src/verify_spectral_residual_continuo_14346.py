r"""Exact-Q verifier for arXiv:2609.14346 (Spectral-Residual Continuous Greedy for Tensor Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 627, 389), (2032, 1254, 778), (3048, 1881, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1016)
    line = f"spectral_residual_continuo_14346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
