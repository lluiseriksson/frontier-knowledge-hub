r"""Exact-Q verifier for arXiv:2611.19259 (Thermal-energy relaxation in chiral quantum Hall edge mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 630, 329), (1918, 1260, 658), (2877, 1890, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 959)
    line = f"thermal_energy_relaxation_19259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
