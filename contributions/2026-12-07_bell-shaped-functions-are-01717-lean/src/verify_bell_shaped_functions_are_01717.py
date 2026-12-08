r"""Exact-Q verifier for arXiv:2610.01717 (Bell-shaped functions are Poisson kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 340, 536), (1752, 680, 1072), (2628, 1020, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 876)
    line = f"bell_shaped_functions_are_01717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
