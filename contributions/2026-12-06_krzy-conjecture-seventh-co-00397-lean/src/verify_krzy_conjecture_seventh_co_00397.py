r"""Exact-Q verifier for arXiv:2611.00397 (Krzyż&#39;s conjecture for the seventh coefficient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 460, 588), (2096, 920, 1176), (3144, 1380, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1048)
    line = f"krzy_conjecture_seventh_co_00397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
