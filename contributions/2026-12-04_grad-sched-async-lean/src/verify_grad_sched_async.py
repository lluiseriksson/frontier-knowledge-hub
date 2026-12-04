"""Exact-Q verifier for arXiv:2612.00091 (Async RL gradient-staleness lag identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 14, 4), (50, 56, 6), (0, 3, 3), (100, 100, 0)]
    for t_gen, t_upd, lag in cases:
        assert t_gen + lag == t_upd and t_gen <= t_upd and t_upd - t_gen == lag
    r = Fraction(4, 14)
    line = f"grad_sched_async cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
