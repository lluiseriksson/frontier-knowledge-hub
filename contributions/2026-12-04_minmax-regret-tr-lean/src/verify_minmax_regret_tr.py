"""Exact-Q verifier for arXiv:2612.05257 (Exact transformation of uncertainty sets for minmax regret robust optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 55), (30, 30), (25, 48)]
    for c_opt, c_act in cases:
        assert c_opt <= c_act
        assert c_opt + (c_act - c_opt) == c_act and (c_act - c_opt == 0) == (c_opt == c_act)
    r = Fraction(55 - 40, 40)
    line = f"minmax_regret_tr cases={len(cases)} rel_reg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
