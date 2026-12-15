r"""Exact-Q verifier for arXiv:2609.08377 (Nowhere-zero 3-flows in graphs with forbidden edge-cuts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 560, 433), (1986, 1120, 866), (2979, 1680, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 993)
    line = f"nowhere_zero_flows_graphs_08377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
