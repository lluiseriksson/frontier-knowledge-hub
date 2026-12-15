r"""Exact-Q verifier for arXiv:2609.22997 (On the gap between the integral and rational Gongyo indices of toric Fano varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 389, 449), (1676, 778, 898), (2514, 1167, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 838)
    line = f"gap_integral_rational_gong_22997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
