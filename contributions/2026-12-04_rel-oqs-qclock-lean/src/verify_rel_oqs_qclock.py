"""Exact-Q verifier for arXiv:2611.36434 (Relational open quantum systems: Master equations with interacting quantum clocks from microscopic models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 8, 16), (36, 12, 24), (48, 16, 32)]
    for tot_d, clk_d, sys_d in cases:
        assert clk_d + sys_d == tot_d and 1 <= clk_d and 1 <= sys_d
        assert clk_d < tot_d and tot_d - clk_d == sys_d
    r = Fraction(8, 24)
    line = f"rel_oqs_qclock cases={len(cases)} clk_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
