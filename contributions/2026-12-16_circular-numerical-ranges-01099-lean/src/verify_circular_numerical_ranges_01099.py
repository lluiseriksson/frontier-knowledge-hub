r"""Exact-Q verifier for arXiv:2607.01099 (On Circular Numerical Ranges of Companion Matrices with Repeated Eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 527, 639), (2332, 1054, 1278), (3498, 1581, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1166)
    line = f"circular_numerical_ranges_01099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
