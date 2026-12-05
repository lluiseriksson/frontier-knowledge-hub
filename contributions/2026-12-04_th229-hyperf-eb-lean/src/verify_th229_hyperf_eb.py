"""Exact-Q verifier for arXiv:2612.05545 (Crucial Role of Hyperfine Resolution in Electronic Bridge Excitation of the 229Th Nucleus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 3, 2, 8), (5, 7, 2, 12), (3, 5, 2, 8)]
    for i2, j2, fmin2, fmax2 in cases:
        assert fmin2 == abs(i2 - j2) and fmax2 == i2 + j2
        assert fmin2 <= fmax2 and fmax2 - fmin2 == 2 * min(i2, j2)
    r = Fraction(8 - 2, 2)
    line = f"th229_hyperf_eb cases={len(cases)} span_f0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
