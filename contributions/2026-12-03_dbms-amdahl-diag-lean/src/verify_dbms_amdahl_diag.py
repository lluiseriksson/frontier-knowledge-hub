"""Exact-Q verifier for arXiv:2612.01313 (Diagnose Before You Tune DBMS Amdahl bottleneck dominance)."""
import hashlib
from fractions import Fraction

def main():
    t_bot, t_other = Fraction(80, 1), Fraction(20, 1)
    # Halving bottleneck vs halving non-bottleneck
    lat_diag = t_bot / 2 + t_other
    lat_blind = t_bot + t_other / 2
    assert lat_diag == Fraction(60, 1) < lat_blind == Fraction(90, 1)
    line = f"base={t_bot+t_other} diag_tuned={lat_diag} blind_tuned={lat_blind}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
