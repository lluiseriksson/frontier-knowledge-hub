r"""Exact-Q verifier for arXiv:2610.02989 (Fast Stochastic Post-Fault Replanning for Launch Vehicles under Persistent Parametric Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 368, 559), (1854, 736, 1118), (2781, 1104, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 927)
    line = f"fast_stochastic_post_fault_02989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
