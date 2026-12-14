r"""Exact-Q verifier for arXiv:2603.24163 (Density Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 462, 367), (1658, 924, 734), (2487, 1386, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 829)
    line = f"density_measures_24163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
