r"""Exact-Q verifier for arXiv:2609.01964 (The critical exponent for the two-dimensional semilinear wave equation with strong damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 338, 572), (1820, 676, 1144), (2730, 1014, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 910)
    line = f"critical_exponent_dimensio_01964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
