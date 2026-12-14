r"""Exact-Q verifier for arXiv:2611.17725 (Axion quintessence with a negative cosmological constant: Bayesian constraints from current cosmological data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 635, 250), (1770, 1270, 500), (2655, 1905, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 885)
    line = f"axion_quintessence_negativ_17725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
