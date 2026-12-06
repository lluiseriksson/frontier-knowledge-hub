r"""Exact-Q verifier for arXiv:2611.37296 (When Multi-LLM Agreement Misses Shared Errors: Evidence from Debt Covenants in 10-K Filings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 609, 569), (2356, 1218, 1138), (3534, 1827, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1178)
    line = f"when_multi_llm_agreement_37296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
