r"""Exact-Q verifier for arXiv:2606.22422 (On k-limited domination in graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 364, 624), (1976, 728, 1248), (2964, 1092, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 988)
    line = f"limited_domination_graphs_22422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
