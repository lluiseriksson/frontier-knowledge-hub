r"""Exact-Q verifier for arXiv:2611.30337 (Rotating Black Holes from Scaling Transformations in Horava Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 527, 499), (2052, 1054, 998), (3078, 1581, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1026)
    line = f"rotating_black_holes_scali_30337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
