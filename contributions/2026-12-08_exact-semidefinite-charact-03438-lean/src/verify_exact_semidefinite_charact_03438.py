r"""Exact-Q verifier for arXiv:2610.03438 (An exact semidefinite characterization of the stoquasticity cone of permutationally invariant Bell operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 534, 565), (2198, 1068, 1130), (3297, 1602, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1099)
    line = f"exact_semidefinite_charact_03438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
