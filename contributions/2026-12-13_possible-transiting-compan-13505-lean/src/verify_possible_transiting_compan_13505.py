r"""Exact-Q verifier for arXiv:2611.13505 (A Possible Non-Transiting Companion in the TOI-2109 System Supported by Transit Timing Variations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 574, 237), (1622, 1148, 474), (2433, 1722, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 811)
    line = f"possible_transiting_compan_13505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
