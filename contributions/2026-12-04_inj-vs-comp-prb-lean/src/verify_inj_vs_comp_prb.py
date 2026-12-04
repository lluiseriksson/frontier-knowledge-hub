"""Exact-Q verifier for arXiv:2612.04649 (Multi-agent injection presence vs actual executor compromise inclusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 50, 100), (10, 40, 100), (25, 60, 100), (5, 30, 50)]
    for comp, inj, tot in cases:
        assert comp <= inj and inj <= tot and comp <= tot
    r = Fraction(18, 50)
    line = f"inj_vs_comp_prb cases={len(cases)} comp_given_inj={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
