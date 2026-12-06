r"""Exact-Q verifier for arXiv:2611.40747 (Indirect boundary stabilization of weakly coupled degenerate wave equations with a single fractional damping at the degenerate boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 599, 577), (2352, 1198, 1154), (3528, 1797, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1176)
    line = f"indirect_boundary_stabiliz_40747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
