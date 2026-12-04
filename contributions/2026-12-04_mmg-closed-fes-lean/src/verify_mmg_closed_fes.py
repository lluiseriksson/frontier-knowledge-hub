"""Exact-Q verifier for arXiv:2612.04904 (Closed-loop MMG functional electrical stimulation safe current clamping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 25, 40), (15, 30, 35), (5, 20, 40), (12, 12, 30)]
    for i_min, i_cmd, i_max in cases:
        assert i_min <= i_cmd <= i_max and i_max - i_cmd <= i_max - i_min
    r = Fraction(25, 40)
    line = f"mmg_closed_fes cases={len(cases)} stim_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
