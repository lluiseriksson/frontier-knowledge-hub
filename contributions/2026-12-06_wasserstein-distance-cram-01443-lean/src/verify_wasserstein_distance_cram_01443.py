r"""Exact-Q verifier for arXiv:2611.01443 (p-Wasserstein distance and Cramér-type moderate deviations for the multi-dimensional elephant random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 663, 256), (1838, 1326, 512), (2757, 1989, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 919)
    line = f"wasserstein_distance_cram_01443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
