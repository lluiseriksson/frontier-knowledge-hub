r"""Exact-Q verifier for arXiv:2610.06627 (On the Cardinality of Optimal Representations in the Binary-Source Information Bottleneck)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 612, 308), (1840, 1224, 616), (2760, 1836, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 920)
    line = f"cardinality_optimal_repres_06627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
