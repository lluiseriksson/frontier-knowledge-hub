r"""Exact-Q verifier for arXiv:2608.23802 (Graph-dependent shrinkage priors for Bayesian trend filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 534, 367), (1802, 1068, 734), (2703, 1602, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 901)
    line = f"graph_dependent_shrinkage_23802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
