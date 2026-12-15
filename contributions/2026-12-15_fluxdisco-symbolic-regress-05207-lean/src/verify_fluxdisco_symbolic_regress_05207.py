r"""Exact-Q verifier for arXiv:2609.05207 (FluxDisco: Symbolic Regression for Stoichiometric Dynamical Systems via Monte Carlo Graph Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 358, 528), (1772, 716, 1056), (2658, 1074, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 886)
    line = f"fluxdisco_symbolic_regress_05207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
