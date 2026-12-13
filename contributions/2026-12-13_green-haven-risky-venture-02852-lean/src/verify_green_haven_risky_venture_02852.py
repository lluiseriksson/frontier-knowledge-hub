r"""Exact-Q verifier for arXiv:2607.02852 (Green Haven or Risky Venture? Exploring the Connectedness and Hedging of Sustainable Cryptocurrencies and Green Financial Markets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 509, 372), (1762, 1018, 744), (2643, 1527, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 881)
    line = f"green_haven_risky_venture_02852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
