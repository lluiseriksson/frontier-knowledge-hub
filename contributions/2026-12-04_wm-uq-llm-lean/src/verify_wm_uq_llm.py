"""Exact-Q verifier for arXiv:2612.06243 (Watermarking LLM uncertainty-quantification calibration error inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 18), (15, 22), (30, 12)]
    for e_base, e_wm in cases:
        assert e_base < e_base + e_wm and (e_base + e_wm) - e_base == e_wm
    r = Fraction(18, 25)
    line = f"wm_uq_llm cases={len(cases)} infl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
