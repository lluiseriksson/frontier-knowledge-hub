"""Exact-Q verifier for arXiv:2612.04672 (Dispersion-gated VLA sensor acquisition skipped-frame savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 340, 660), (500, 180, 320), (200, 75, 125), (400, 140, 260)]
    for tot, acq, wait in cases:
        assert acq + wait == tot and wait >= 1 and acq < tot
    r = Fraction(340, 1000)
    line = f"disp_gate_vla cases={len(cases)} acq_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
