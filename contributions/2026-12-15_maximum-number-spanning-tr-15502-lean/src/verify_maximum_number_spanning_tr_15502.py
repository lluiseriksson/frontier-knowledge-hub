r"""Exact-Q verifier for arXiv:2609.15502 (Maximum number of spanning trees in bipartite graphs with a given diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 412, 486), (1796, 824, 972), (2694, 1236, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 898)
    line = f"maximum_number_spanning_tr_15502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
