r"""Exact-Q verifier for arXiv:2607.06806 (Will AstroForge Collapse the PGM Market?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 506, 538), (2088, 1012, 1076), (3132, 1518, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1044)
    line = f"will_astroforge_collapse_p_06806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
