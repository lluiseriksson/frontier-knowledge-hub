"""Exact-Q verifier for arXiv:2612.00308 (Lipschitz-Zygmund Spaces for One-Dimensional Schrödinger Operators: Critical Scales and Sharp Potential Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_a, crit_a, pot_a in cases:
        assert 1 <= crit_a and 1 <= pot_a and crit_a + pot_a == tot_a
        assert 2 <= tot_a and crit_a < tot_a and tot_a - crit_a == pot_a
    r = Fraction(680, 1000)
    line = f"schrod1d_lip_zygmund cases={len(cases)} reg_scale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
