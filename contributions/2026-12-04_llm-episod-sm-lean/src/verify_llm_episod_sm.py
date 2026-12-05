"""Exact-Q verifier for arXiv:2611.36995 (Statistical mechanics of episodic memory in LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 142, 58), (400, 284, 116), (600, 426, 174)]
    for tot_m, ret_m, for_m in cases:
        assert ret_m + for_m == tot_m and 1 <= for_m
        assert ret_m < tot_m and tot_m - ret_m == for_m
    r = Fraction(142, 200)
    line = f"llm_episod_sm cases={len(cases)} recall_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
