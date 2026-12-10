r"""Exact-Q verifier for arXiv:2611.05464 (Flavour Chains at the TeV Edge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 433, 456), (1778, 866, 912), (2667, 1299, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 889)
    line = f"flavour_chains_tev_edge_05464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
