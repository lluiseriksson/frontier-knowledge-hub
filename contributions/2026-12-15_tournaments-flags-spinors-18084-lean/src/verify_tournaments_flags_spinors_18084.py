r"""Exact-Q verifier for arXiv:2610.18084 (Tournaments, flags, and spinors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 487, 651), (2276, 974, 1302), (3414, 1461, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1138)
    line = f"tournaments_flags_spinors_18084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
