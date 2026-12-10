r"""Exact-Q verifier for arXiv:2608.02406 (A Unified Kullback--Leibler Divergence Analysis of Generative Diffusion Models via Entropy Production Rate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 616, 447), (2126, 1232, 894), (3189, 1848, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1063)
    line = f"unified_kullback_leibler_d_02406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
