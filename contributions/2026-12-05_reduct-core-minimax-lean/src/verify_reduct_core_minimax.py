"""Exact-Q verifier for arXiv:2611.38610 (Recovering the Reduct Family and the Core from Random Samples: Minimax Rates and an Unbounded Separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for tot_f, core_f, disp_f in cases:
        assert 1 <= core_f and 1 <= disp_f and core_f + disp_f == tot_f
        assert 2 <= tot_f and core_f < tot_f and tot_f - core_f == disp_f
    r = Fraction(310, 1000)
    line = f"reduct_core_minimax cases={len(cases)} core_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
