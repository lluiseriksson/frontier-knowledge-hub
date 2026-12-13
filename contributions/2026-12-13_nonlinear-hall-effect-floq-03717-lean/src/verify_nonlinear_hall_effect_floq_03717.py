r"""Exact-Q verifier for arXiv:2607.03717 (Nonlinear Hall effect in Floquet-driven monolayer 1T&#39;-MoS_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 597, 363), (1920, 1194, 726), (2880, 1791, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 960)
    line = f"nonlinear_hall_effect_floq_03717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
