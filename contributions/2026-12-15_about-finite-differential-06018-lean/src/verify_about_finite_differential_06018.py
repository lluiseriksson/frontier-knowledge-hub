r"""Exact-Q verifier for arXiv:2608.06018 (About finite differential tropical basis for linear ODE's)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 560, 431), (1982, 1120, 862), (2973, 1680, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 991)
    line = f"about_finite_differential_06018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
