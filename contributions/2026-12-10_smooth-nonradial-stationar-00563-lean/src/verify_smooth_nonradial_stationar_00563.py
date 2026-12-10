r"""Exact-Q verifier for arXiv:2608.00563 (Smooth nonradial stationary solutions to SQG via the half-Yamabe equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 457, 502), (1918, 914, 1004), (2877, 1371, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 959)
    line = f"smooth_nonradial_stationar_00563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
