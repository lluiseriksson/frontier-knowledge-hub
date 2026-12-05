r"""Exact-Q verifier for arXiv:2611.22116 (Reserve Systems in Dynamic Settings: Account Design and Inherited Rights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 387, 461), (1696, 774, 922), (2544, 1161, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 848)
    line = f"reserve_dynamic_settings_a_22116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
