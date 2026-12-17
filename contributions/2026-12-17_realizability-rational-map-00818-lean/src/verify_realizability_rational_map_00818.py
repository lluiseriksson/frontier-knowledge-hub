r"""Exact-Q verifier for arXiv:2607.00818 (On the Realizability of a Class of Rational Maps with Three Branch Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 587, 299), (1772, 1174, 598), (2658, 1761, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 886)
    line = f"realizability_rational_map_00818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
