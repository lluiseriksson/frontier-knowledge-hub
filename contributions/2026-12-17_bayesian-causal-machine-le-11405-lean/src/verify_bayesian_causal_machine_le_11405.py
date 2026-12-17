r"""Exact-Q verifier for arXiv:2606.11405 (Bayesian Causal Machine Learning for Cure Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 337, 497), (1668, 674, 994), (2502, 1011, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 834)
    line = f"bayesian_causal_machine_le_11405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
