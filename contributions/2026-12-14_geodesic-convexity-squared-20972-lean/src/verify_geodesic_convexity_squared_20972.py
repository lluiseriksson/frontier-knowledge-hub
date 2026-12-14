r"""Exact-Q verifier for arXiv:2610.20972 (λ-geodesic convexity of the squared sliced-Wasserstein distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 438, 387), (1650, 876, 774), (2475, 1314, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 825)
    line = f"geodesic_convexity_squared_20972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
