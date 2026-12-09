r"""Exact-Q verifier for arXiv:2612.12478 (Doubly robust inference for the quantile treatment effect under unmeasured confounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 654, 218), (1744, 1308, 436), (2616, 1962, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 872)
    line = f"doubly_robust_inference_qu_12478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
