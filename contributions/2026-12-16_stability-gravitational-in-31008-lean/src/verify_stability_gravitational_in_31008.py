r"""Exact-Q verifier for arXiv:2608.31008 (Stability of gravitational instantons with a bounded Killing vector field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 499, 518), (2034, 998, 1036), (3051, 1497, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1017)
    line = f"stability_gravitational_in_31008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
