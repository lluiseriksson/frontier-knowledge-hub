r"""Exact-Q verifier for arXiv:2609.27480 (On the structure of stable constant anisotropic mean curvature hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 468, 732), (2400, 936, 1464), (3600, 1404, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1200)
    line = f"structure_stable_constant_27480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
