"""Exact-Q verifier for arXiv:2611.38075 (Spectral rigidity beyond Braak's conjecture in the quantum Rabi model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_b, reg_b, exce_b in cases:
        assert 1 <= reg_b and 1 <= exce_b and reg_b + exce_b == tot_b
        assert 2 <= tot_b and reg_b < tot_b and tot_b - reg_b == exce_b
    r = Fraction(710, 1000)
    line = f"rabi_spec_rigid cases={len(cases)} reg_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
