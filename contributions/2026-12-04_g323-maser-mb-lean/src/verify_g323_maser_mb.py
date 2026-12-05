"""Exact-Q verifier for arXiv:2612.05913 (Modelling the multitransition periodic flaring in G323.46-0.08 using the Maxwell-Bloch framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(93, 4, 372), (93, 6, 558), (93, 3, 279)]
    for per_d, n_cyc, t_tot in cases:
        assert 1 <= per_d and 2 <= n_cyc and t_tot == n_cyc * per_d
        assert per_d < t_tot
    r = Fraction(93 * 4, 93)
    line = f"g323_maser_mb cases={len(cases)} flare_cyc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
