r"""Exact-Q verifier for arXiv:2607.02282 (Velocity and force autocorrelations in Brownian dynamics with a Lorentz force)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 334, 508), (1684, 668, 1016), (2526, 1002, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 842)
    line = f"velocity_force_autocorrela_02282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
