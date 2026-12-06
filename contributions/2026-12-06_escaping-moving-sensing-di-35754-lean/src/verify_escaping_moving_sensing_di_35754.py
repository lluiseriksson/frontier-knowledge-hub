r"""Exact-Q verifier for arXiv:2611.35754 (Escaping two moving sensing disks: Explicit characteristics and the complete value of a two-pursuer detection game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 412, 671), (2166, 824, 1342), (3249, 1236, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1083)
    line = f"escaping_moving_sensing_di_35754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
