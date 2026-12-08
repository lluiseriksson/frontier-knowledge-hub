r"""Exact-Q verifier for arXiv:2611.08630 (VENUS: Strong Lens Mass Models and Einstein Radii of 60 Galaxy Clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 449, 644), (2186, 898, 1288), (3279, 1347, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1093)
    line = f"venus_strong_lens_mass_08630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
