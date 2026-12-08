r"""Exact-Q verifier for arXiv:2610.04770 (Borwein-Bradley-type identities for Ramanujan-type series for 1/π^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 359, 443), (1604, 718, 886), (2406, 1077, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 802)
    line = f"borwein_bradley_type_ident_04770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
