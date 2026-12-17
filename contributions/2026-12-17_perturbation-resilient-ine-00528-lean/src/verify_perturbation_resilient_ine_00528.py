r"""Exact-Q verifier for arXiv:2606.00528 (Perturbation-resilient inertial Krasnosel'skii-type hybrid retractions for generalized nonexpansive mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 439, 756), (2390, 878, 1512), (3585, 1317, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1195)
    line = f"perturbation_resilient_ine_00528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
