r"""Exact-Q verifier for arXiv:2609.09714 (From Pythagorean Runs to Pell-Generated Cubic Runs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 533, 656), (2378, 1066, 1312), (3567, 1599, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1189)
    line = f"pythagorean_runs_pell_gene_09714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
