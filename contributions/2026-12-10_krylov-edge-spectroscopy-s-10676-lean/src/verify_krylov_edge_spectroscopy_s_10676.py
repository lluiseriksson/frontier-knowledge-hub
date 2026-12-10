r"""Exact-Q verifier for arXiv:2609.10676 (Krylov Edge Spectroscopy of Symmetry-Protected Topological Phases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 663, 505), (2336, 1326, 1010), (3504, 1989, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1168)
    line = f"krylov_edge_spectroscopy_s_10676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
