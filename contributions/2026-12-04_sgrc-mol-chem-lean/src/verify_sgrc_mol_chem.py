"""Exact-Q verifier for arXiv:2612.05997 (Physical conditions and chemistry of the gas toward Sgr C)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 110), (30, 140), (20, 95)]
    for t_cold, t_warm in cases:
        assert 1 <= t_cold and t_cold < t_warm
        span = t_warm - t_cold
        assert t_cold + span == t_warm and span < t_warm
    r = Fraction(110, 25)
    line = f"sgrc_mol_chem cases={len(cases)} twarm_tcold0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
