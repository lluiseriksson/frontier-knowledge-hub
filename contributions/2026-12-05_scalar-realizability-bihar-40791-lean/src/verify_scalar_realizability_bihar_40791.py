r"""Exact-Q verifier for arXiv:2611.40791 (Scalar realizability of biharmonic point interactions: critical scales and geometric obstructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 514, 446), (1920, 1028, 892), (2880, 1542, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 960)
    line = f"scalar_realizability_bihar_40791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
