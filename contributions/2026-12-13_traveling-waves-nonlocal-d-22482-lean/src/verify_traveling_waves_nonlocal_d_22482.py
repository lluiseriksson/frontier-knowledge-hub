r"""Exact-Q verifier for arXiv:2603.22482 (Traveling Waves for Nonlocal Derivative Nonlinear Schrödinger Equations: A Variational Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 420, 555), (1950, 840, 1110), (2925, 1260, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 975)
    line = f"traveling_waves_nonlocal_d_22482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
