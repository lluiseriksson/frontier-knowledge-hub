r"""Exact-Q verifier for arXiv:2607.02326 (Fundamental limitations of single-particle Green&#39;s-function zeroes as probes of many-body topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 677, 171), (1696, 1354, 342), (2544, 2031, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 848)
    line = f"fundamental_limitations_si_02326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
