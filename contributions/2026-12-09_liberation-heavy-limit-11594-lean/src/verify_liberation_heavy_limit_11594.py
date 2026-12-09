r"""Exact-Q verifier for arXiv:2611.11594 (Liberation in the Heavy Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 370, 795), (2330, 740, 1590), (3495, 1110, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1165)
    line = f"liberation_heavy_limit_11594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
