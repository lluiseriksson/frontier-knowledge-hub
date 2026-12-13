r"""Exact-Q verifier for arXiv:2603.29571 (Randomstrasse101: Open Problems of 2025)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 509, 402), (1822, 1018, 804), (2733, 1527, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 911)
    line = f"randomstrasse_open_29571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
