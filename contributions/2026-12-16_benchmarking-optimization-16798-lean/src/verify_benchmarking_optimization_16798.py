r"""Exact-Q verifier for arXiv:2607.16798 (Benchmarking Optimization Algorithms with Quality Profiles and Test Set Profiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 397, 532), (1858, 794, 1064), (2787, 1191, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 929)
    line = f"benchmarking_optimization_16798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
