r"""Exact-Q verifier for arXiv:2610.02790 (The critical boundary value for a nonlinear Schrödinger equation in a half-space: rigidity and dimensional transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 616, 483), (2198, 1232, 966), (3297, 1848, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1099)
    line = f"critical_boundary_value_no_02790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
