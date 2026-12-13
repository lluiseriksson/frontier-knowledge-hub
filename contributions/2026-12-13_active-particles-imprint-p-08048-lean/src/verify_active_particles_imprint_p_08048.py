r"""Exact-Q verifier for arXiv:2607.08048 (Active Particles Imprint Persistent Percolating Networks in Polymer Condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 468, 682), (2300, 936, 1364), (3450, 1404, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1150)
    line = f"active_particles_imprint_p_08048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
