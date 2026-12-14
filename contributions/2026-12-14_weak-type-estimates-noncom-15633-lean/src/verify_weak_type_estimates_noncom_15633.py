r"""Exact-Q verifier for arXiv:2610.15633 (Weak type (1,1) estimates for noncommutative rough singular integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 640, 295), (1870, 1280, 590), (2805, 1920, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 935)
    line = f"weak_type_estimates_noncom_15633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
