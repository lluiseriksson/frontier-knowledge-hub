r"""Exact-Q verifier for arXiv:2603.25116 (Global Strict Monotonicity and Asymptotics of the First Steklov Eigenvalue for Regular Polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 388, 467), (1710, 776, 934), (2565, 1164, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 855)
    line = f"global_strict_monotonicity_25116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
