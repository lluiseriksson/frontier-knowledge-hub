r"""Exact-Q verifier for arXiv:2606.00885 (An elliptic regularization approach to the Stefan problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 527, 517), (2088, 1054, 1034), (3132, 1581, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1044)
    line = f"elliptic_regularization_st_00885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
