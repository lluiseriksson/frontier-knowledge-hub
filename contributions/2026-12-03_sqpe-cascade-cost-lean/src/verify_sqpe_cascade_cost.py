"""Exact-Q verifier for arXiv:2612.00949 (SQPE decision-model + LLM cascade cost savings)."""
import hashlib
from fractions import Fraction

def main():
    n_rows, n_dm = 1000, 820
    c_dm, c_llm = 1, 50
    cascade_cost = n_dm * c_dm + (n_rows - n_dm) * c_llm
    llm_only = n_rows * c_llm
    saved = llm_only - cascade_cost
    assert saved == n_dm * (c_llm - c_dm)
    speedup = Fraction(llm_only, cascade_cost)
    assert speedup > 5
    line = f"llm_only={llm_only} cascade={cascade_cost} speedup={speedup}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
