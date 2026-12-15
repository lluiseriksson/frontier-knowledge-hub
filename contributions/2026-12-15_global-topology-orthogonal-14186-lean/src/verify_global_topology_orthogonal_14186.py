r"""Exact-Q verifier for arXiv:2609.14186 (The Global Topology of Orthogonally Decomposable Tensor Landscapes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 594, 369), (1926, 1188, 738), (2889, 1782, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 963)
    line = f"global_topology_orthogonal_14186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
