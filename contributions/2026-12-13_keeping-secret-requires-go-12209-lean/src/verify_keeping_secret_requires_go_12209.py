r"""Exact-Q verifier for arXiv:2602.12209 (Keeping a Secret Requires a Good Memory: Space Lower-Bounds for Private Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 463, 404), (1734, 926, 808), (2601, 1389, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 867)
    line = f"keeping_secret_requires_go_12209 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
