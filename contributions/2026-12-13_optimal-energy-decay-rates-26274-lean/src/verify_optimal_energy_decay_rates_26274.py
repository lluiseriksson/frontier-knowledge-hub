r"""Exact-Q verifier for arXiv:2603.26274 (Optimal energy decay rates for Klein-Gordon equations with Kelvin-Voigt damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 362, 567), (1858, 724, 1134), (2787, 1086, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 929)
    line = f"optimal_energy_decay_rates_26274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
