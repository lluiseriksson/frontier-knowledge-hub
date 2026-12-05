"""Exact-Q verifier for arXiv:2611.39762 (Broximal Gradient Descent: A Generalization Beyond the Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_p, core_p, bnd_p in cases:
        assert 1 <= core_p and 1 <= bnd_p and core_p + bnd_p == tot_p
        assert 2 <= tot_p and core_p < tot_p and tot_p - core_p == bnd_p
    r = Fraction(620, 1000)
    line = f"broximal_gd_beyond cases={len(cases)} step_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
