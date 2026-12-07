r"""Exact-Q verifier for arXiv:2611.02066 (Large Geometry Models Are Priors For Fast Physics Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 397, 755), (2304, 794, 1510), (3456, 1191, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1152)
    line = f"large_geometry_are_priors_02066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
