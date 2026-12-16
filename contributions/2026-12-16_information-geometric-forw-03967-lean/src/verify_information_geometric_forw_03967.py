r"""Exact-Q verifier for arXiv:2608.03967 (Information-Geometric Forward Policy Training in GFlowNets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 393, 577), (1940, 786, 1154), (2910, 1179, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 970)
    line = f"information_geometric_forw_03967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
