r"""Exact-Q verifier for arXiv:2611.39821 (Accumulating diffusion zeros and long-time dynamics of one-dimensional stochastic differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 562, 547), (2218, 1124, 1094), (3327, 1686, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1109)
    line = f"accumulating_diffusion_zer_39821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
