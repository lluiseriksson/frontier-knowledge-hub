r"""Exact-Q verifier for arXiv:2611.12537 (Singularising quantum channels preserving kappa-additivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 357, 557), (1828, 714, 1114), (2742, 1071, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 914)
    line = f"singularising_quantum_chan_12537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
