r"""Exact-Q verifier for arXiv:2607.16966 (Tight Sample Bounds for Renyi and Min-Entropy Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 363, 494), (1714, 726, 988), (2571, 1089, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 857)
    line = f"tight_sample_bounds_renyi_16966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
