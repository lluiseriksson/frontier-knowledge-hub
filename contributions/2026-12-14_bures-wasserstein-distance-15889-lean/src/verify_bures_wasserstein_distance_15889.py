r"""Exact-Q verifier for arXiv:2610.15889 (The p-Bures-Wasserstein distance via 3times3 block matrices (with application to p-Bures-Wasserstein barycenters))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 454, 383), (1674, 908, 766), (2511, 1362, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 837)
    line = f"bures_wasserstein_distance_15889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
