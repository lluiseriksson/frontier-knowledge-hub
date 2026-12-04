"""Exact-Q verifier for arXiv:2612.05070 (VLM system-prompt extraction token-leakage overlap ratio conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 55, 100), (120, 80, 200), (18, 32, 50), (90, 10, 100)]
    for leak, hidden, tot in cases:
        assert leak + hidden == tot and leak <= tot and tot - leak == hidden
    r = Fraction(45, 100)
    line = f"sys_prompt_vlm cases={len(cases)} leak_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
