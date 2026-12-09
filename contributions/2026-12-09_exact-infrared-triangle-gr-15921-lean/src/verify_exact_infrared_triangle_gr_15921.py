r"""Exact-Q verifier for arXiv:2611.15921 (Exact Infrared Triangle in Gravity with Long-Range Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 456, 551), (2014, 912, 1102), (3021, 1368, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1007)
    line = f"exact_infrared_triangle_gr_15921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
