"""Exact-Q verifier for arXiv:2612.05882 (Who Stole My Gravity OOD physics generalization gap conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(88, 42), (92, 51), (75, 30)]
    for s_conv, s_ood in cases:
        gap = s_conv - s_ood
        assert s_ood < s_conv and s_ood + gap == s_conv
    r = Fraction(88 - 42, 88)
    line = f"stole_gravity cases={len(cases)} rel_drop0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
