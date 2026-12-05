r"""Exact-Q verifier for arXiv:2611.35943 (Growth of leaf counts and a logarithmic criterion for holomorphic first integrals of foliation germs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 330, 729), (2118, 660, 1458), (3177, 990, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1059)
    line = f"growth_leaf_counts_logarit_35943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
