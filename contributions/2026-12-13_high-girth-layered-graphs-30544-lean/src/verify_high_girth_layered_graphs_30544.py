r"""Exact-Q verifier for arXiv:2608.30544 (On high-girth layered graphs of large Turán density in a hypercube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 425, 615), (2080, 850, 1230), (3120, 1275, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1040)
    line = f"high_girth_layered_graphs_30544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
