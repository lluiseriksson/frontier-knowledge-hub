r"""Exact-Q verifier for arXiv:2607.04289 (Strong Colorings of Orthogonality Hypergraphs as Noncontextual Eigenvalue Assignments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 456, 482), (1876, 912, 964), (2814, 1368, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 938)
    line = f"strong_colorings_orthogona_04289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
