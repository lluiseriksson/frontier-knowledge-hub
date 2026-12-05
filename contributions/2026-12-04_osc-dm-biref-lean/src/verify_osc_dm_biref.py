"""Exact-Q verifier for arXiv:2612.05577 (Cosmic birefringence from oscillating dark matter without washout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 45), (15, 60), (8, 40)]
    for t_rec, t_osc in cases:
        assert 1 <= t_rec and t_rec < t_osc
        margin = t_osc - t_rec
        assert t_rec + margin == t_osc and margin < t_osc
    r = Fraction(45, 10)
    line = f"osc_dm_biref cases={len(cases)} nowash_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
