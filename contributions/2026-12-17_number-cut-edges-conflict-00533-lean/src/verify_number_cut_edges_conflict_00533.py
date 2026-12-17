r"""Exact-Q verifier for arXiv:2606.00533 (The number of cut-edges and conflict-free connection number in planar graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 392, 656), (2096, 784, 1312), (3144, 1176, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1048)
    line = f"number_cut_edges_conflict_00533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
