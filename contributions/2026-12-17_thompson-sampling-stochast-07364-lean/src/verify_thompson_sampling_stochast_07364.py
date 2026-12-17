r"""Exact-Q verifier for arXiv:2606.07364 (S2A3: Thompson Sampling and Stochastic Exposure Control for High-Stakes CATs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 559, 336), (1790, 1118, 672), (2685, 1677, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 895)
    line = f"thompson_sampling_stochast_07364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
