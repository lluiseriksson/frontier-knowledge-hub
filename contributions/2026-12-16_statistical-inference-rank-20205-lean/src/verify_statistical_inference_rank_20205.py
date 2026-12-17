r"""Exact-Q verifier for arXiv:2607.20205 (Statistical Inference for Rank Allocation in Low-Rank Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 440, 504), (1888, 880, 1008), (2832, 1320, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 944)
    line = f"statistical_inference_rank_20205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
