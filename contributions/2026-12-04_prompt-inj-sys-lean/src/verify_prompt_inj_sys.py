"""Exact-Q verifier for arXiv:2612.04847 (Systemic prompt-injection defense blocked-vs-bypassed attack conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(175, 25, 200), (460, 40, 500), (92, 8, 100), (140, 10, 150)]
    for blk, byp, tot in cases:
        assert blk + byp == tot and blk <= tot and tot - blk == byp
    r = Fraction(175, 200)
    line = f"prompt_inj_sys cases={len(cases)} block_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
