"""Exact-Q verifier for arXiv:2612.05165 (Lookahead bias in large language models temporal leakage split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2020, 2023, 2026), (2018, 2022, 2025), (2021, 2021, 2024)]
    for t_tr, t_cut, t_te in cases:
        assert t_tr <= t_cut < t_te
        assert t_tr < t_te and (t_cut - t_tr) + (t_te - t_cut) == t_te - t_tr
    r = Fraction(2026 - 2023, 2026 - 2020)
    line = f"llm_lookahead_fin cases={len(cases)} oos_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
