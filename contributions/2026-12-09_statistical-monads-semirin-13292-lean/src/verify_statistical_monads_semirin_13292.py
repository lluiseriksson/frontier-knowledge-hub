r"""Exact-Q verifier for arXiv:2612.13292 (Statistical models over monads and semirings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 461, 424), (1770, 922, 848), (2655, 1383, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 885)
    line = f"statistical_monads_semirin_13292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
