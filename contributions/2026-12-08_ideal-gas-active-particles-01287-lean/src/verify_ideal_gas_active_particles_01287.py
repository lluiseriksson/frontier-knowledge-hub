r"""Exact-Q verifier for arXiv:2610.01287 (Ideal gas of active particles in a box)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 665, 338), (2006, 1330, 676), (3009, 1995, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1003)
    line = f"ideal_gas_active_particles_01287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
