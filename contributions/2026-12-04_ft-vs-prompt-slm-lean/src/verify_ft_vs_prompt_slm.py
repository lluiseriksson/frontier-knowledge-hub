"""Exact-Q verifier for arXiv:2612.05231 (Fine-tuning vs prompting SLM break-even query volume threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 1, 6, 120), (1000, 2, 12, 150), (300, 1, 4, 150)]
    for c_ft, c_inf_ft, c_inf_pr, n_q in cases:
        assert c_ft + n_q * c_inf_ft < n_q * c_inf_pr
    r = Fraction(500 + 120 * 1, 120 * 6)
    line = f"ft_vs_prompt_slm cases={len(cases)} cost_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
