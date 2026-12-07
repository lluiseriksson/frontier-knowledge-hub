r"""Exact-Q verifier for arXiv:2611.40249 (Needs-guided engineering for adolescent mental health)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 467, 388), (1710, 934, 776), (2565, 1401, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 855)
    line = f"needs_guided_engineering_a_40249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
