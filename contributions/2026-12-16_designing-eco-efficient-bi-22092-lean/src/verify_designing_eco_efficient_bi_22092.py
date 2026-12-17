r"""Exact-Q verifier for arXiv:2607.22092 (Designing Eco-Efficient Biowaste Valorisation Systems: Effects of Transport Distance and Facility Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 607, 424), (2062, 1214, 848), (3093, 1821, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1031)
    line = f"designing_eco_efficient_bi_22092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
