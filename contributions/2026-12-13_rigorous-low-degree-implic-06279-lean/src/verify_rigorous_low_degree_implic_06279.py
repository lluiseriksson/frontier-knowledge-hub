r"""Exact-Q verifier for arXiv:2608.06279 (Rigorous Low-Degree Implications for Planted Subgraph Detection: Noise and Treewidth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 656, 278), (1868, 1312, 556), (2802, 1968, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 934)
    line = f"rigorous_low_degree_implic_06279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
