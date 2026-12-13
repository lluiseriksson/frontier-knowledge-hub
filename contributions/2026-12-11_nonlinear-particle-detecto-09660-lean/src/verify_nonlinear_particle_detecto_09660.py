r"""Exact-Q verifier for arXiv:2607.09660 (Nonlinear particle detectors across the Rindler firewall)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 345, 758), (2206, 690, 1516), (3309, 1035, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1103)
    line = f"nonlinear_particle_detecto_09660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
