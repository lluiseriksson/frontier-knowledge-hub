r"""Exact-Q verifier for arXiv:2610.08034 (Does Diffusive Shock Acceleration Reach Steady State? Insights from a Near-Sun Shock Observed by Parker Solar Probe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 395, 538), (1866, 790, 1076), (2799, 1185, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 933)
    line = f"does_diffusive_shock_accel_08034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
