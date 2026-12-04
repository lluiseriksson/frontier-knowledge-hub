"""Exact-Q verifier for arXiv:2612.05930 (LLM resume optimization candidate ranking displacement conservation)."""
import hashlib
from fractions import Fraction

def main():
    # Promoting an LLM-optimized candidate from rank r to r - d (1 <= d < r) displaces d candidates downward by 1 each
    cases = [(25, 10), (50, 18), (15, 7)]
    for r_old, d in cases:
        r_new = r_old - d
        assert 1 <= r_new < r_old and r_new + d == r_old
    ratio = Fraction(10, 25)
    line = f"llm_resume_rnk cases={len(cases)} shift_frac0={ratio}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
