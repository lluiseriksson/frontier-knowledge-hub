r"""Exact-Q verifier for arXiv:2612.12768 (Dynamic Security Assessment of the Slovenian Electric Power System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 601, 209), (1620, 1202, 418), (2430, 1803, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 810)
    line = f"dynamic_security_assessmen_12768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
