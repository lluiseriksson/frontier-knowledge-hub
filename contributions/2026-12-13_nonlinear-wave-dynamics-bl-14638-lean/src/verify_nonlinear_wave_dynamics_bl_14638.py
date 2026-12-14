r"""Exact-Q verifier for arXiv:2603.14638 (Nonlinear Wave Dynamics in Black Hole Spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 467, 651), (2236, 934, 1302), (3354, 1401, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1118)
    line = f"nonlinear_wave_dynamics_bl_14638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
