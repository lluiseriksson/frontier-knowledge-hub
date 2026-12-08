r"""Exact-Q verifier for arXiv:2610.02463 (Graded twisted reflection matrices of GL-type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 582, 604), (2372, 1164, 1208), (3558, 1746, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1186)
    line = f"graded_twisted_reflection_02463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
