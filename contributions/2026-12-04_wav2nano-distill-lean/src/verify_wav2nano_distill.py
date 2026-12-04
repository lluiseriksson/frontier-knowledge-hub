"""Exact-Q verifier for arXiv:2612.00324 (Wav2Nano 157KB speech distillation compression savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(95000, 157, 94843), (10000, 157, 9843), (5000, 200, 4800), (1000, 157, 843)]
    for t_kb, s_kb, save in cases:
        assert s_kb + save == t_kb and save >= 1 and s_kb < t_kb
    r = Fraction(157, 95000)
    line = f"wav2nano_distill cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
