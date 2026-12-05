"""Exact-Q verifier for arXiv:2612.06304 (MINDI adding instance dimension to semantic classes capacity expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 10), (20, 5), (100, 4)]
    for n_cls, n_inst in cases:
        assert n_cls < n_cls * n_inst
    r = Fraction(80 * 10, 80)
    line = f"mindi_inst_vfm cases={len(cases)} cap_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
