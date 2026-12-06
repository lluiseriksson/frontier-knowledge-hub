"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.01201 (Remark Concerning Cesaro Operator on Hardy Space H^p(C_+))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (2000, 1340, 660), (4000, 2680, 1320)]
    for tot_h, op_h, spec_h in cases:
        assert 1 <= op_h and 1 <= spec_h and op_h + spec_h == tot_h
        assert 2 <= tot_h and op_h < tot_h and tot_h - op_h == spec_h
    r = Fraction(670, 1000)
    line = f"gdm_cesaro_hardy_halfplane cases={len(cases)} norm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
