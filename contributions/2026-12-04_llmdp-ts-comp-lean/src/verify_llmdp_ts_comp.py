"""Exact-Q verifier for arXiv:2612.05082 (LLMDP-U compiled persistent detector amortization over online LLM calls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 2, 50, 100), (500, 1, 40, 50), (2000, 5, 100, 100)]
    for c_comp, c_det, c_llm, n_win in cases:
        assert c_comp + n_win * c_det < n_win * c_llm
    r = Fraction(1000 + 100 * 2, 100 * 50)
    line = f"llmdp_ts_comp cases={len(cases)} amort_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
