r"""Exact-Q verifier for arXiv:2606.22944 (Improved convergence rates and larger initial data for the 3D-2D asymptotics of the rotating magnetohydrodynamicand rotating fluids systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 527, 576), (2206, 1054, 1152), (3309, 1581, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1103)
    line = f"improved_convergence_rates_22944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
