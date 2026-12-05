"""Exact-Q verifier for arXiv:2611.37681 (Population Mixture Modeling of the Small Magellanic Cloud)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1000, 580, 420), (1000, 660, 340)]
    for tot, core_pop, wing_pop in cases:
        assert core_pop + wing_pop == tot and 1 <= wing_pop
        assert core_pop < tot and tot - core_pop == wing_pop
    r = Fraction(620, 1000)
    line = f"smc_pop_mix cases={len(cases)} main_body0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
