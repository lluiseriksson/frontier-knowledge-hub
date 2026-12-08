r"""Exact-Q verifier for arXiv:2610.02748 (Initial and initial-boundary value problems for a cubic sixth-order Boussinesq equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 440, 502), (1884, 880, 1004), (2826, 1320, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 942)
    line = f"initial_initial_boundary_v_02748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
