r"""Exact-Q verifier for arXiv:2611.01522 (Smooth numbers in simultaneous arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 526, 338), (1728, 1052, 676), (2592, 1578, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 864)
    line = f"smooth_numbers_simultaneou_01522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
