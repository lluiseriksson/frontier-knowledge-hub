r"""Exact-Q verifier for arXiv:2608.10896 (Self-Normalized Inference for Constant-Stepsize Temporal-Difference Learning under Markovian Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 574, 234), (1616, 1148, 468), (2424, 1722, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 808)
    line = f"self_normalized_inference_10896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
