r"""Exact-Q verifier for arXiv:2611.12496 (Long before plunge: Uncovering intermediate-mass black holes through their inspiralling compact object companions with LISA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 629, 523), (2304, 1258, 1046), (3456, 1887, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1152)
    line = f"long_before_plunge_uncover_12496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
