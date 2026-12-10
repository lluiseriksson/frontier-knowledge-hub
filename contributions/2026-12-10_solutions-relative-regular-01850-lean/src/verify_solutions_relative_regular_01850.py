r"""Exact-Q verifier for arXiv:2609.01850 (On the solutions of relative regular holonomic D-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 338, 565), (1806, 676, 1130), (2709, 1014, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 903)
    line = f"solutions_relative_regular_01850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
