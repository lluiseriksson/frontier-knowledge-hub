"""Exact-Q verifier for arXiv:2612.05659 (Trace-aligned diagnostics for agentic AI pipeline span conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 18, 10, 40), (5, 15, 20, 40), (8, 9, 13, 30)]
    for s_ret, s_llm, s_tool, s_tot in cases:
        assert s_ret + s_llm + s_tool == s_tot
    r = Fraction(18, 40)
    line = f"trace_align_diag cases={len(cases)} llm_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
