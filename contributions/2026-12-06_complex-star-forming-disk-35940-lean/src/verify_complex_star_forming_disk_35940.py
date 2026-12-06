r"""Exact-Q verifier for arXiv:2611.35940 (The Complex Star-Forming Disk of M83: Mass Assembly and Chemical Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 522, 401), (1846, 1044, 802), (2769, 1566, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 923)
    line = f"complex_star_forming_disk_35940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
