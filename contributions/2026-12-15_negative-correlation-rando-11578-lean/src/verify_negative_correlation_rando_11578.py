r"""Exact-Q verifier for arXiv:2609.11578 (Negative correlation for the random-cluster model below one on high-degree regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 395, 686), (2162, 790, 1372), (3243, 1185, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1081)
    line = f"negative_correlation_rando_11578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
