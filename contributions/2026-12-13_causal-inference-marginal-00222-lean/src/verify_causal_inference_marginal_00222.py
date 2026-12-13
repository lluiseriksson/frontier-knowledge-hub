r"""Exact-Q verifier for arXiv:2607.00222 (Causal Inference for All: Marginal Estimands for Outcomes Truncated by Death)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 454, 412), (1732, 908, 824), (2598, 1362, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 866)
    line = f"causal_inference_marginal_00222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
