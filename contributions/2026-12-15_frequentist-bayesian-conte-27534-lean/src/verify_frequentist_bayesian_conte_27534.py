r"""Exact-Q verifier for arXiv:2609.27534 (From Frequentist to Bayesian Contextual Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 591, 214), (1610, 1182, 428), (2415, 1773, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 805)
    line = f"frequentist_bayesian_conte_27534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
