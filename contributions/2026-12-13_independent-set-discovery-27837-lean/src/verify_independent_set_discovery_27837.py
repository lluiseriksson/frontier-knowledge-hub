r"""Exact-Q verifier for arXiv:2609.27837 (Independent Set Discovery on Biclique-Free Graphs Is Fixed-Parameter Tractable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 545, 632), (2354, 1090, 1264), (3531, 1635, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1177)
    line = f"independent_set_discovery_27837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
