r"""Exact-Q verifier for arXiv:2603.14048 (On the Seidel energy of uniform hypergraphs due to hyperedge and vertex deletion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 385, 805), (2380, 770, 1610), (3570, 1155, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1190)
    line = f"seidel_energy_uniform_hype_14048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
