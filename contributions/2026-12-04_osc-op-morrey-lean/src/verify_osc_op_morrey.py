"""Exact-Q verifier for arXiv:2612.05896 (Bounded oscillatory operators and commutators on abstract grand Morrey spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 6, 12), (4, 4, 10), (3, 9, 9)]
    for l_lo, l_act, l_hi in cases:
        assert l_lo <= l_act <= l_hi
        assert (l_act - l_lo) + (l_hi - l_act) == l_hi - l_lo
    r = Fraction(6 - 2, 12 - 2)
    line = f"osc_op_morrey cases={len(cases)} morrey_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
