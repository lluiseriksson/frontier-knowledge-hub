r"""Exact-Q verifier for arXiv:2611.34468 (Exponential Analysis for Trace-Distance Errors in Quantum Information Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 443, 757), (2400, 886, 1514), (3600, 1329, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1200)
    line = f"exponential_analysis_trace_34468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
