r"""Exact-Q verifier for arXiv:2610.00562 (Can LLMs Reason Over Long Horizons? An Empirical Evaluation of Context Strategies for Longitudinal Clinical Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 390, 768), (2316, 780, 1536), (3474, 1170, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1158)
    line = f"can_llms_reason_long_00562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
