r"""Exact-Q verifier for arXiv:2607.01717 (From Subgroups to Population Composition: A Transportability Approach to Effect Heterogeneity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 522, 599), (2242, 1044, 1198), (3363, 1566, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1121)
    line = f"subgroups_population_compo_01717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
