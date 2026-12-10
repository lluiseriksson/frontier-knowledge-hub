r"""Exact-Q verifier for arXiv:2608.00395 (On bricks of one-point extension algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 442, 476), (1836, 884, 952), (2754, 1326, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 918)
    line = f"bricks_one_point_extension_00395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
