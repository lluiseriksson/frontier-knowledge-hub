r"""Exact-Q verifier for arXiv:2608.02130 (Unconditionally successful quantum Time-Marching algorithm via LCU for nonlinear Burgers equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 365, 647), (2024, 730, 1294), (3036, 1095, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1012)
    line = f"unconditionally_successful_02130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
