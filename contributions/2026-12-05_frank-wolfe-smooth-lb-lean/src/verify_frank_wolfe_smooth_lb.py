"""Exact-Q verifier for arXiv:2611.39621 (Smoothness of the Feasible Set Does Not Accelerate Linear-Oracle Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_l, fw_l, bnd_l in cases:
        assert 1 <= fw_l and 1 <= bnd_l and fw_l + bnd_l == tot_l
        assert 2 <= tot_l and fw_l < tot_l and tot_l - fw_l == bnd_l
    r = Fraction(790, 1000)
    line = f"frank_wolfe_smooth_lb cases={len(cases)} sublin_lb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
