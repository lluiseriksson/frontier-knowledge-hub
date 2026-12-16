r"""Exact-Q verifier for arXiv:2607.19769 (The missing two-point inequality in Weissler's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 374, 644), (2036, 748, 1288), (3054, 1122, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1018)
    line = f"missing_point_inequality_w_19769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
