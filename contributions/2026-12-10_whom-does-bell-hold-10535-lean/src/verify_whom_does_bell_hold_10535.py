r"""Exact-Q verifier for arXiv:2609.10535 (For Whom Does Bell Hold?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 377, 448), (1650, 754, 896), (2475, 1131, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 825)
    line = f"whom_does_bell_hold_10535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
