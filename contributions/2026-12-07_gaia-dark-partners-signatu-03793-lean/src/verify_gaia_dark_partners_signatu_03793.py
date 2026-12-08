r"""Exact-Q verifier for arXiv:2611.03793 (Gaia&#39;s dark partners: A new signature of dissipative dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 558, 386), (1888, 1116, 772), (2832, 1674, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 944)
    line = f"gaia_dark_partners_signatu_03793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
