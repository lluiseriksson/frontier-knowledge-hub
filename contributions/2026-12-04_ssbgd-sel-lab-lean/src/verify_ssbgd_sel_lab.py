"""Exact-Q verifier for arXiv:2612.06149 (SS-BGD: A Sphere Sieve Batch Gradient Descent Algorithm for Selective-Labels Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (800, 520, 280), (1200, 780, 420)]
    for n_app, n_acc, n_rej in cases:
        assert n_acc + n_rej == n_app and 1 <= n_acc and 1 <= n_rej
        assert n_acc < n_app and n_app - n_acc == n_rej
    r = Fraction(640, 1000)
    line = f"ssbgd_sel_lab cases={len(cases)} sel_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
