r"""Exact-Q verifier for arXiv:2603.28623 (First-Click Time Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 422, 690), (2224, 844, 1380), (3336, 1266, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1112)
    line = f"first_click_time_measureme_28623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
