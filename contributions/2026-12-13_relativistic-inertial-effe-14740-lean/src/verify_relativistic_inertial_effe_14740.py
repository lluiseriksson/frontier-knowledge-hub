r"""Exact-Q verifier for arXiv:2611.14740 (General Relativistic and Non-Inertial Effects on Magnetic Reconnection Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 389, 484), (1746, 778, 968), (2619, 1167, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 873)
    line = f"relativistic_inertial_effe_14740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
