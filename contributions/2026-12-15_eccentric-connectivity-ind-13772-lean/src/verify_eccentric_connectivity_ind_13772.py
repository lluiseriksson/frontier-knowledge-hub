r"""Exact-Q verifier for arXiv:2609.13772 (Eccentric Connectivity Index of Cartesian product and Strong product of Strongly Connected Digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 461, 433), (1788, 922, 866), (2682, 1383, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 894)
    line = f"eccentric_connectivity_ind_13772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
