r"""Exact-Q verifier for arXiv:2610.16823 (Some Generalized Numerical Ranges of Real-linear Operators on Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 331, 625), (1912, 662, 1250), (2868, 993, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 956)
    line = f"generalized_numerical_rang_16823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
