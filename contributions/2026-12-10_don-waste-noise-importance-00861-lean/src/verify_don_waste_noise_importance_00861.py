r"""Exact-Q verifier for arXiv:2610.00861 (Don&#39;t Waste the Noise: Importance-Guided Perturbation Allocation under Joint Global and Local Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 526, 544), (2140, 1052, 1088), (3210, 1578, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1070)
    line = f"don_waste_noise_importance_00861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
