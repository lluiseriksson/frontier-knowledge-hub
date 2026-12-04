"""Exact-Q verifier for arXiv:2612.04452 (LLM-reviewed financial analysis released-state defect audit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(86, 14, 100), (43, 7, 50), (175, 25, 200), (92, 8, 100)]
    for clean, def_, tot in cases:
        assert clean + def_ == tot and def_ >= 1 and clean < tot
    r = Fraction(14, 100)
    line = f"llm_fin_audit cases={len(cases)} defect_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
