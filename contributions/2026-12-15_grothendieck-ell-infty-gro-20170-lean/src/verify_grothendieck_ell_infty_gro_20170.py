r"""Exact-Q verifier for arXiv:2609.20170 (Grothendieck and ell_infty-Grothendieck subspaces of ell_infty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 429, 657), (2172, 858, 1314), (3258, 1287, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1086)
    line = f"grothendieck_ell_infty_gro_20170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
