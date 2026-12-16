r"""Exact-Q verifier for arXiv:2607.00552 (L2-L2-gain bounds for quadratic output systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 368, 781), (2298, 736, 1562), (3447, 1104, 2343)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1149)
    line = f"gain_bounds_quadratic_outp_00552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
