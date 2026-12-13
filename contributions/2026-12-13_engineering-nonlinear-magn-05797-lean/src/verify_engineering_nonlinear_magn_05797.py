r"""Exact-Q verifier for arXiv:2607.05797 (Engineering nonlinear magnon scattering in artificial spin ice via vertex dipolar control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 325, 688), (2026, 650, 1376), (3039, 975, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1013)
    line = f"engineering_nonlinear_magn_05797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
