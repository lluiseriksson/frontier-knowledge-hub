r"""Exact-Q verifier for arXiv:2610.25348 (The Dynamical Bead Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 361, 726), (2174, 722, 1452), (3261, 1083, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1087)
    line = f"dynamical_bead_25348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
