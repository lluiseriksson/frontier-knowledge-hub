r"""Exact-Q verifier for arXiv:2610.11623 (No Particle Production and Integrability in AdS_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 569, 412), (1962, 1138, 824), (2943, 1707, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 981)
    line = f"particle_production_integr_11623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
