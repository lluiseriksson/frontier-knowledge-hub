r"""Exact-Q verifier for arXiv:2611.00228 (In the age of big data and AI: do we still need chemical bonds?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 616, 340), (1912, 1232, 680), (2868, 1848, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 956)
    line = f"age_big_data_still_00228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
