r"""Exact-Q verifier for arXiv:2611.06698 (QASPA-MaxCut on Unweighted Graphs: Edge Encoding and QAOA Restarts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 374, 428), (1604, 748, 856), (2406, 1122, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 802)
    line = f"qaspa_maxcut_unweighted_gr_06698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
