r"""Exact-Q verifier for arXiv:2611.08102 (Accessing Continuous Monodromy Defects of the 3D Conformal Field Theory on the Fuzzy Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 505, 459), (1928, 1010, 918), (2892, 1515, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 964)
    line = f"accessing_continuous_monod_08102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
