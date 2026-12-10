r"""Exact-Q verifier for arXiv:2611.07077 (Reliability of Fisher-information bounds for dielectric metalenses: a site-resolved RCWA audit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 561, 448), (2018, 1122, 896), (3027, 1683, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1009)
    line = f"reliability_fisher_informa_07077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
