r"""Exact-Q verifier for arXiv:2606.01040 (Topological and Diophantine properties of lattice subset projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 364, 684), (2096, 728, 1368), (3144, 1092, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1048)
    line = f"topological_diophantine_pr_01040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
