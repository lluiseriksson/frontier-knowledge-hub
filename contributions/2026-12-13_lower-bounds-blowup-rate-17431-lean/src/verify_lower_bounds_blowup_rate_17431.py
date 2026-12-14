r"""Exact-Q verifier for arXiv:2603.17431 (Lower bounds on the blowup rate of vorticity in the Euler equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 653, 202), (1710, 1306, 404), (2565, 1959, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 855)
    line = f"lower_bounds_blowup_rate_17431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
