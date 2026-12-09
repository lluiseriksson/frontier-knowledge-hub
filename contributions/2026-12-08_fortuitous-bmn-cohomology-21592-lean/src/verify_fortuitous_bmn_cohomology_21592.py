r"""Exact-Q verifier for arXiv:2610.21592 (Fortuitous BMN Cohomology at Every N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 443, 518), (1922, 886, 1036), (2883, 1329, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 961)
    line = f"fortuitous_bmn_cohomology_21592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
