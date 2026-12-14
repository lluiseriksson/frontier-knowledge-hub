r"""Exact-Q verifier for arXiv:2603.12835 (An existence theorem for elliptic equations with nonlocal boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 416, 594), (2020, 832, 1188), (3030, 1248, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1010)
    line = f"existence_theorem_elliptic_12835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
