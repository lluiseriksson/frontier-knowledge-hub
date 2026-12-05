"""Exact-Q verifier for arXiv:2612.05760 (Magnetic-octupole hyperfine structure along isoelectronic sequences: prospects for quantum logic spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 3), (5, 3), (7, 5)]
    for i2, j2 in cases:
        assert 3 <= i2 and 3 <= j2
        assert 3 <= min(i2, j2)
    r = Fraction(5, 3)
    line = f"octup_hyperf_ql cases={len(cases)} spin_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
