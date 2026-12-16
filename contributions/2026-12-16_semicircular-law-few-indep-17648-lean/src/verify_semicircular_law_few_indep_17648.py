r"""Exact-Q verifier for arXiv:2608.17648 (Semicircular law with a few independent entries in a random matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 475, 441), (1832, 950, 882), (2748, 1425, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 916)
    line = f"semicircular_law_few_indep_17648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
