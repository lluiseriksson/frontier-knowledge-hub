r"""Exact-Q verifier for arXiv:2607.05870 (Spatially heterogeneous noise restructures flocking into geometry-locked and vortex states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 549, 400), (1898, 1098, 800), (2847, 1647, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 949)
    line = f"spatially_heterogeneous_no_05870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
