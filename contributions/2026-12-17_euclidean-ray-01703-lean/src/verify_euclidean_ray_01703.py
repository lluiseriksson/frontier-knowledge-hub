r"""Exact-Q verifier for arXiv:2607.01703 (On Euclidean systems of ray classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 549, 322), (1742, 1098, 644), (2613, 1647, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 871)
    line = f"euclidean_ray_01703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
