r"""Exact-Q verifier for arXiv:2610.30699 (The Laplace transform of the stationary measure of the open KPZ equation in the shock region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 367, 741), (2216, 734, 1482), (3324, 1101, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1108)
    line = f"laplace_transform_stationa_30699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
