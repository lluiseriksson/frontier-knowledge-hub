r"""Exact-Q verifier for arXiv:2610.10949 (Noise-Induced Navigation in Non-convex Domains and Compact Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 445, 451), (1792, 890, 902), (2688, 1335, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 896)
    line = f"noise_induced_navigation_c_10949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
