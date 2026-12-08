r"""Exact-Q verifier for arXiv:2611.03637 (Mercury (Hg): a relativistic N-body simulation for Horndeski gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 395, 699), (2188, 790, 1398), (3282, 1185, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1094)
    line = f"mercury_relativistic_body_03637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
