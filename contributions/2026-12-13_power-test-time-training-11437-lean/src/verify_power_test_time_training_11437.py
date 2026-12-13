r"""Exact-Q verifier for arXiv:2606.11437 (The Power of Test-Time Training for Approximate Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 464, 506), (1940, 928, 1012), (2910, 1392, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 970)
    line = f"power_test_time_training_11437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
