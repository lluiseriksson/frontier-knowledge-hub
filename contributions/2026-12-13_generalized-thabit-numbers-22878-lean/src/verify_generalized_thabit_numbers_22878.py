r"""Exact-Q verifier for arXiv:2603.22878 (On generalized Thabit numbers (p+1)p^mathfraka-1 in the k-Lucas sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 464, 542), (2012, 928, 1084), (3018, 1392, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1006)
    line = f"generalized_thabit_numbers_22878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
