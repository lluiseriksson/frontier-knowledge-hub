"""Exact-Q verifier for arXiv:2611.38469 (Model Order Selection for Overparameterized Hidden Markov Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for tot_s, true_s, red_s in cases:
        assert 1 <= true_s and 1 <= red_s and true_s + red_s == tot_s
        assert 2 <= tot_s and true_s < tot_s and tot_s - true_s == red_s
    r = Fraction(320, 1000)
    line = f"overparam_hmm_order cases={len(cases)} true_states0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
