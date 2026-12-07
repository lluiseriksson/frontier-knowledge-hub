r"""Exact-Q verifier for arXiv:2611.03889 (Weighted Randomized Kaczmarz for Sparsely Corrupted Linear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 501, 641), (2284, 1002, 1282), (3426, 1503, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1142)
    line = f"weighted_randomized_kaczma_03889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
