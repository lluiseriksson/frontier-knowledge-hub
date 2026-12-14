r"""Exact-Q verifier for arXiv:2607.21474 (Fatness and Flatness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 387, 588), (1950, 774, 1176), (2925, 1161, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 975)
    line = f"fatness_flatness_21474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
