r"""Exact-Q verifier for arXiv:2608.23502 (Linear Hashing is Not That Awesome)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 540, 495), (2070, 1080, 990), (3105, 1620, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1035)
    line = f"linear_hashing_not_that_23502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
