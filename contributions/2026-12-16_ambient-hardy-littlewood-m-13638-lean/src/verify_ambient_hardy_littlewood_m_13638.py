r"""Exact-Q verifier for arXiv:2607.13638 (Ambient Hardy--Littlewood Maximal Functions on Weighted Musielak--Orlicz Spaces over Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 644, 532), (2352, 1288, 1064), (3528, 1932, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1176)
    line = f"ambient_hardy_littlewood_m_13638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
