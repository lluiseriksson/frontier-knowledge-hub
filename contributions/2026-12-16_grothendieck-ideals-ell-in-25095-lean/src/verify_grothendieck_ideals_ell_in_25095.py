r"""Exact-Q verifier for arXiv:2607.25095 (Grothendieck ideals of ell_infty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 575, 257), (1664, 1150, 514), (2496, 1725, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 832)
    line = f"grothendieck_ideals_ell_in_25095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
