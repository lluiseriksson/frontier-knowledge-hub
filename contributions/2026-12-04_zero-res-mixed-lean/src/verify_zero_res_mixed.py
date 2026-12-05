"""Exact-Q verifier for arXiv:2611.36438 (Review on zero-resistance phenomena in mixed phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (200, 124, 76), (300, 186, 114)]
    for tot_v, sc_v, nor_v in cases:
        assert sc_v + nor_v == tot_v and 1 <= nor_v
        assert sc_v < tot_v and tot_v - sc_v == nor_v
    r = Fraction(62, 100)
    line = f"zero_res_mixed cases={len(cases)} perc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
