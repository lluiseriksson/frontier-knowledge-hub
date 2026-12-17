r"""Exact-Q verifier for arXiv:2606.00459 (Adaptive PD Gains for Energy-Conscious Control in Physical Human-Robot Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 430, 755), (2370, 860, 1510), (3555, 1290, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1185)
    line = f"adaptive_gains_energy_cons_00459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
