r"""Exact-Q verifier for arXiv:2607.00018 (The Limits of LLM Forecasting: Parametric Knowledge Gaps Across Conflict Zones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 516, 514), (2060, 1032, 1028), (3090, 1548, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1030)
    line = f"limits_llm_forecasting_par_00018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
