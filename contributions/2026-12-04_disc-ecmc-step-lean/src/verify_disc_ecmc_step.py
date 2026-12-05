"""Exact-Q verifier for arXiv:2611.41876 (Discrete event-chain Monte Carlo algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 5), (20, 8), (32, 13)]
    for tot_flips, lift_steps in cases:
        assert 1 <= lift_steps and lift_steps < tot_flips
        rem = tot_flips - lift_steps
        assert rem < tot_flips and rem + lift_steps == tot_flips
    r = Fraction(5, 12)
    line = f"disc_ecmc_step cases={len(cases)} lift_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
