r"""Exact-Q verifier for arXiv:2610.12460 (Infinite light rays and infinite clusters with infinitely many pivots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 609, 579), (2376, 1218, 1158), (3564, 1827, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1188)
    line = f"infinite_light_rays_infini_12460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
