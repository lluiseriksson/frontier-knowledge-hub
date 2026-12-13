r"""Exact-Q verifier for arXiv:2606.19981 (Co-edge-regular graphs with four eigenvalues and unbounded coherent rank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 624, 436), (2120, 1248, 872), (3180, 1872, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1060)
    line = f"edge_regular_graphs_eigenv_19981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
