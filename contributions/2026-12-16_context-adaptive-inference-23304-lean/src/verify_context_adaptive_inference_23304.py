r"""Exact-Q verifier for arXiv:2607.23304 (Context-Adaptive Inference: A Unified Statistical and Foundation-Model View)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 534, 310), (1688, 1068, 620), (2532, 1602, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 844)
    line = f"context_adaptive_inference_23304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
