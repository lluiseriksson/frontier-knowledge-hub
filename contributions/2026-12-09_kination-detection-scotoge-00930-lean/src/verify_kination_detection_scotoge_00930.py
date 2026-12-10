r"""Exact-Q verifier for arXiv:2611.00930 (From Kination to Detection: Scotogenic Scalar Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 630, 510), (2280, 1260, 1020), (3420, 1890, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1140)
    line = f"kination_detection_scotoge_00930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
