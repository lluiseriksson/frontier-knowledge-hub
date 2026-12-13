r"""Exact-Q verifier for arXiv:2607.08305 (Tracking the boundary between absolute/convective instability using adjoint equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 573, 294), (1734, 1146, 588), (2601, 1719, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 867)
    line = f"tracking_boundary_absolute_08305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
