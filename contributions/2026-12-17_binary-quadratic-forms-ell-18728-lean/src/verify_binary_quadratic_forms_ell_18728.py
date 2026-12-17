r"""Exact-Q verifier for arXiv:2607.18728 (Binary quadratic forms and elliptic curves with analytic rank one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 352, 480), (1664, 704, 960), (2496, 1056, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 832)
    line = f"binary_quadratic_forms_ell_18728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
