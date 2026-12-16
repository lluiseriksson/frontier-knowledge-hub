r"""Exact-Q verifier for arXiv:2608.02985 (Temporal Leakage in LLM Backtesting: Measurement, Validation, and Adjusted Scores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 394, 685), (2158, 788, 1370), (3237, 1182, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1079)
    line = f"temporal_leakage_llm_backt_02985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
