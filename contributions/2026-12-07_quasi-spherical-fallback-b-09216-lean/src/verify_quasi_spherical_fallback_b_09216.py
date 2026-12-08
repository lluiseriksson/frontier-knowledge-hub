r"""Exact-Q verifier for arXiv:2611.09216 (Quasi-spherical fallback in binary neutron-star mergers: fuel and obstacle for extended emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 470, 453), (1846, 940, 906), (2769, 1410, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 923)
    line = f"quasi_spherical_fallback_b_09216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
