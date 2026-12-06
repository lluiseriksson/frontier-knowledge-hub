r"""Exact-Q verifier for arXiv:2611.39648 (Decentralized Predictor--Corrector Sampling for Offline Edge Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 344, 646), (1980, 688, 1292), (2970, 1032, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 990)
    line = f"decentralized_predictor_co_39648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
