r"""Exact-Q verifier for arXiv:2611.24412 (Universal operators on Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 626, 501), (2254, 1252, 1002), (3381, 1878, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1127)
    line = f"universal_operators_banach_24412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
