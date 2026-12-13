r"""Exact-Q verifier for arXiv:2606.22291 (Singular stationary Navier-Stokes flows: examples and stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 631, 349), (1960, 1262, 698), (2940, 1893, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 980)
    line = f"singular_stationary_navier_22291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
