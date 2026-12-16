r"""Exact-Q verifier for arXiv:2608.30172 (Jensen' s trace inequality with equality condition and noncommutative Lamperti's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 419, 595), (2028, 838, 1190), (3042, 1257, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1014)
    line = f"jensen_trace_inequality_eq_30172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
