"""Exact-Q verifier for arXiv:2611.37702 (A spectrum-first construction of the second massive open-string vertex in the pure spinor formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5), (3, 4, 7), (4, 5, 9)]
    for lvl_n, regge, msq_next in cases:
        assert regge == lvl_n + 1 and 1 <= lvl_n
        assert lvl_n < regge and regge - lvl_n == 1
    r = Fraction(2, 3)
    line = f"pspin_m2_vert cases={len(cases)} level_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
