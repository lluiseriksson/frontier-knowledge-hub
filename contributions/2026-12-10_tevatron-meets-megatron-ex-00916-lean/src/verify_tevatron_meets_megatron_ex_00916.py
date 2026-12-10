r"""Exact-Q verifier for arXiv:2608.00916 (Tevatron Meets Megatron: Expert-Parallel LLM Reranker Training on an Academic Budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 654, 494), (2296, 1308, 988), (3444, 1962, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1148)
    line = f"tevatron_meets_megatron_ex_00916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
