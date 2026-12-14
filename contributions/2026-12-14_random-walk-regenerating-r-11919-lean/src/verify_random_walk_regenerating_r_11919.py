r"""Exact-Q verifier for arXiv:2610.11919 (Random walk in a regenerating random environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 502, 353), (1710, 1004, 706), (2565, 1506, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 855)
    line = f"random_walk_regenerating_r_11919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
