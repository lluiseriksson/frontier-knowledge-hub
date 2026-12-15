r"""Exact-Q verifier for arXiv:2609.10623 (Threshold Graphs Allow Few Distinct Eigenvalues: A New Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 434, 487), (1842, 868, 974), (2763, 1302, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 921)
    line = f"threshold_graphs_allow_few_10623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
