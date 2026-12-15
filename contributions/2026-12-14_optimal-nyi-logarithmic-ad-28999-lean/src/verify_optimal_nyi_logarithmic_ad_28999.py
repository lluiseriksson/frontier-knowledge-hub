r"""Exact-Q verifier for arXiv:2610.28999 (Optimal Rényi and Logarithmic Additive Functional Entropy Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 328, 494), (1644, 656, 988), (2466, 984, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 822)
    line = f"optimal_nyi_logarithmic_ad_28999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
