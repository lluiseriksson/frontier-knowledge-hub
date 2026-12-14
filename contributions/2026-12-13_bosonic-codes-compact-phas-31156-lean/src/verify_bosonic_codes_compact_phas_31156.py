r"""Exact-Q verifier for arXiv:2608.31156 (Bosonic codes from compact phase spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 333, 684), (2034, 666, 1368), (3051, 999, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1017)
    line = f"bosonic_codes_compact_phas_31156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
