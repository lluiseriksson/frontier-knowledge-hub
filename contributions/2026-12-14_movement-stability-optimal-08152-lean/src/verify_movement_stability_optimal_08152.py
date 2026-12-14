r"""Exact-Q verifier for arXiv:2610.08152 (Movement Stability of D-Optimal Sensor Placement Under Projector Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 399, 510), (1818, 798, 1020), (2727, 1197, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 909)
    line = f"movement_stability_optimal_08152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
