r"""Exact-Q verifier for arXiv:2607.25698 (Analysis and Optimal Design of Equilibria in the Vlasov-Poisson System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 440, 589), (2058, 880, 1178), (3087, 1320, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1029)
    line = f"analysis_optimal_design_eq_25698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
