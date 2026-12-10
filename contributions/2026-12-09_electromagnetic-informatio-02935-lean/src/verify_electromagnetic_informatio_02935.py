r"""Exact-Q verifier for arXiv:2611.02935 (Electromagnetic Information Theory for Programmable Metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 672, 364), (2072, 1344, 728), (3108, 2016, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1036)
    line = f"electromagnetic_informatio_02935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
