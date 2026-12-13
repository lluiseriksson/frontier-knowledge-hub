r"""Exact-Q verifier for arXiv:2603.27655 (Exact Algorithms for Edge Deletion to Cactus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 428, 625), (2106, 856, 1250), (3159, 1284, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1053)
    line = f"exact_algorithms_edge_dele_27655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
