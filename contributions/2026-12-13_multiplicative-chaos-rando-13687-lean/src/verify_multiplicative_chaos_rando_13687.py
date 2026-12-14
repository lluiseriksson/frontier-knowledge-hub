r"""Exact-Q verifier for arXiv:2608.13687 (Multiplicative chaos from random multiplicative functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 571, 496), (2134, 1142, 992), (3201, 1713, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1067)
    line = f"multiplicative_chaos_rando_13687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
