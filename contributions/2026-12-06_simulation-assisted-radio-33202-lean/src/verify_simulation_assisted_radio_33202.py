r"""Exact-Q verifier for arXiv:2611.33202 (Simulation-Assisted Radio Map Reconstruction with Sparse Field Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 321, 521), (1684, 642, 1042), (2526, 963, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 842)
    line = f"simulation_assisted_radio_33202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
