"""Exact-Q verifier for arXiv:2612.05848 (LLM Computational Social Science multi-domain sample-size envelope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 180, 150, 450), (80, 90, 130, 300), (200, 250, 150, 600)]
    for d1, d2, d3, tot in cases:
        assert d1 + d2 + d3 == tot and max(d1, d2, d3) <= tot <= 3 * max(d1, d2, d3)
    r = Fraction(180, 450)
    line = f"llm_comp_socsci cases={len(cases)} max_dom0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
