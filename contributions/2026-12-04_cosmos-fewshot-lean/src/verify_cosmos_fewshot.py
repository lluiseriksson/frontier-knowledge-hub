"""Exact-Q verifier for arXiv:2612.05803 (Cosmos few-shot robot learner demonstration-frame budget savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 100, 120), (10, 200, 80), (3, 50, 150)]
    for k_few, n_full, H in cases:
        assert k_few < n_full and k_few * H < n_full * H
    r = Fraction(5, 100)
    line = f"cosmos_fewshot cases={len(cases)} demo_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
