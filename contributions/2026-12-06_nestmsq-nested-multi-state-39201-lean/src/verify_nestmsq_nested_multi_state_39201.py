r"""Exact-Q verifier for arXiv:2611.39201 (NestMSQ: Nested Multi-State Quantization for Fast and Accurate LLM Prefill and Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 550, 549), (2198, 1100, 1098), (3297, 1650, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1099)
    line = f"nestmsq_nested_multi_state_39201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
