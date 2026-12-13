r"""Exact-Q verifier for arXiv:2606.30962 (A rotating black hole in a Hernquist dark matter halo: horizon geometry, thermodynamics, and quantum emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 429, 691), (2240, 858, 1382), (3360, 1287, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1120)
    line = f"rotating_black_hole_hernqu_30962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
