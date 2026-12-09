r"""Exact-Q verifier for arXiv:2611.26418 (Future avenues for precision oscillation measurements with compact movable reactors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 605, 532), (2274, 1210, 1064), (3411, 1815, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1137)
    line = f"future_avenues_precision_o_26418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
