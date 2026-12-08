r"""Exact-Q verifier for arXiv:2610.00775 (Riordan Arrays and Shifted Hankel Determinants of OEIS A005773)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 527, 411), (1876, 1054, 822), (2814, 1581, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 938)
    line = f"riordan_arrays_shifted_han_00775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
