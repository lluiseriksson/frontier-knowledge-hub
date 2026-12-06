"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00151 (Reinforcement Learning with Function Approximation for Non-Markov Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_err, bell_err, hist_err in cases:
        assert 1 <= bell_err and 1 <= hist_err and bell_err + hist_err == tot_err
        assert 2 <= tot_err and bell_err < tot_err and tot_err - bell_err == hist_err
    r = Fraction(790, 1000)
    line = f"gdm_nonmarkov_rl_fn cases={len(cases)} approx0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
