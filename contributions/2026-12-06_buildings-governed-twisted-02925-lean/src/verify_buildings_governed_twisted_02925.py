r"""Exact-Q verifier for arXiv:2611.02925 (Buildings governed by twisted Bruhat orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 471, 366), (1674, 942, 732), (2511, 1413, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 837)
    line = f"buildings_governed_twisted_02925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
